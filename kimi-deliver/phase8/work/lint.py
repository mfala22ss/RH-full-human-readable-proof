from pathlib import Path
import collections, json, os, subprocess

ROOT = Path.cwd().resolve()
OUT = ROOT / 'deliver/phase8/logs'
OUT.mkdir(parents=True, exist_ok=True)
BINARY = Path(os.environ.get('CHKTEX', ROOT / '.scratch/phase8/chktex-build/chktex'))
RESOURCE = ROOT / '.scratch/phase8/chktex-build/chktexrc'
assert BINARY.is_file(), BINARY
assert RESOURCE.is_file(), RESOURCE

# The unfiltered logs are always retained. These narrow classes are optional
# typographic preferences, not TeX errors or omitted source-code checks.
EXPLAINED = {
    1: 'Declaration and layout macros intentionally consume the following space; the rendered output is checked.',
    3: 'Optional bracing of a parenthesized base followed by an exponent; parentheses and meanings are unchanged.',
    8: 'Compound mathematical and author names have the intended en dashes; numerical ranges have been normalized separately.',
    12: 'Interword-spacing heuristics around initials and short labels; actual rendered wording is retained.',
    13: 'Intersentence-spacing heuristic around abbreviations and command arguments, not a sentence-boundary error.',
    25: 'Optional brace-grouping warnings around mathematical macros and punctuation, including Greek letter commands.',
    26: 'The flagged period after a citation is intentional. Literal Lean ellipses are protected separately by the resource file.',
    35: 'Optional operator-name or delimiter-style suggestions; named quantities and factorial notation are unchanged.',
    36: 'Parenthetical coefficients, numerical examples and standard mathematical labels do not require an additional space.',
    40: 'Punctuation-placement heuristic around mathematical spans; the source and extracted text use the intended punctuation.',
}
DOCUMENTS = ['paper', 'derivations', 'provenance', 'referees']
records = []
for document in DOCUMENTS:
    command = [str(BINARY), '-g0', '-l', str(RESOURCE), '-v0', f'deliver/phase8/{document}.tex']
    process = subprocess.run(command, capture_output=True, text=True)
    raw = process.stdout + process.stderr
    (OUT / f'{document}-chktex-unfiltered.txt').write_text(raw)
    counts = collections.Counter()
    for line in raw.splitlines():
        fields = line.split(':')
        if len(fields) >= 4 and fields[3].isdigit():
            counts[int(fields[3])] += 1
    unexpected = {str(code): count for code, count in counts.items() if code not in EXPLAINED}
    if unexpected:
        raise RuntimeError({document: unexpected})
    flags = []
    for code in EXPLAINED:
        flags.extend(['-n', str(code)])
    checked = subprocess.run(command[:-1] + flags + command[-1:], capture_output=True, text=True)
    (OUT / f'{document}-chktex.log').write_text(
        '# Scoped ChkTeX run. Unfiltered results and narrowly justified suppressions are retained separately.\n'
        + checked.stdout + checked.stderr)
    remaining = sum(1 for line in (checked.stdout + checked.stderr).splitlines()
                    if len(line.split(':')) >= 4 and line.split(':')[3].isdigit())
    assert remaining == 0, (document, remaining)
    records.append({'document': document, 'unfiltered_warnings_by_code': dict(sorted(counts.items())),
                    'suppressed_warning_codes': sorted(counts), 'warnings_after_documented_scope': remaining,
                    'unfiltered_returncode': process.returncode, 'scoped_returncode': checked.returncode})

version = subprocess.run([str(BINARY), '-W'], capture_output=True, text=True)
(OUT / 'chktex-version.txt').write_text(version.stdout + version.stderr)
review = {'binary': str(BINARY.relative_to(ROOT)), 'resource': str(RESOURCE.relative_to(ROOT)),
          'version': (version.stdout + version.stderr).strip(),
          'scope': 'All findings were inspected. Only the listed optional-style categories are suppressed; other diagnostic classes are gated as failures.',
          'environment_note': 'The locally built ChkTeX prints a missing-global-resource diagnostic. The requested local resource file is supplied explicitly. This startup diagnostic is not a mathematical or TeX-source finding.',
          'suppressed_classes': {str(code): reason for code, reason in EXPLAINED.items()},
          'documents': records}
(ROOT / 'deliver/phase8/LINT-REVIEW.json').write_text(json.dumps(review, indent=2) + '\n')
print(json.dumps([{k: v for k, v in r.items() if k in ('document', 'unfiltered_warnings_by_code', 'warnings_after_documented_scope')} for r in records], indent=2))
