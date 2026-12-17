from pathlib import Path
import hashlib, json, os, shutil, stat, subprocess, tempfile, time, zipfile

ROOT = Path.cwd().resolve()
OUT = ROOT / 'deliver/phase8'
ARCHIVE = OUT / 'phase8.zip'
PIN = '72fead102f663d5c7a407964a13dc0cf9d977207'
REFORMATTED_DATE = (2026, 12, 17, 0, 0, 0)
DOCS = ['paper', 'derivations', 'provenance', 'referees']
SCRIPT_FILES = {
    'prelude.tex', 'build_documents.py', 'model.py', 'typography.py', 'core-sections.tex',
    'exchange-statement.tex', 'exchange-fragment.tex', 'certification.tex', 'concordance.tex',
    'gaps-and-limitations.tex', 'changelog.tex', 'bibliography-audit.tex', 'bibliography-standard.tex',
    'referee-note-static.tex', 'generate_report.py', 'declaration-locations.json',
    'declaration-grades.json', 'visual-inspection.json', 'axioms-output.tex', 'verify_companions.py', 'lint.py',
    'classification.json', 'selected-msc-records.tsv', 'msc.tex', 'quality.tex', 'build.sh', 'validate_documents.py', 'package.py',
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def files_for_archive():
    files = set()
    for doc in DOCS:
        files.add(OUT / f'{doc}.pdf')
        files.add(OUT / f'{doc}.tex')
    for name in ['VALIDATION.json', 'LINT-REVIEW.json', 'README.md']:
        files.add(OUT / name)
    for doc in DOCS:
        for suffix in ['.log', '-latexmk.log', '-text.txt', '-chktex.log', '-chktex-unfiltered.txt', '-fonts.txt']:
            files.add(OUT / 'logs' / (doc + suffix))
    for name in ['chktex-version.txt', 'lint-driver.log', 'companions-driver.log',
                 'document-validation.log', 'document-validation-preliminary.log']:
        files.add(OUT / 'logs' / name)
    for name in SCRIPT_FILES:
        files.add(ROOT / 'work/phase8' / name)
    files.add(ROOT / 'work/phase7/entries.json')
    for path in (ROOT / 'work/phase8/companions-lean4.35').glob('*'):
        if path.is_file():
            files.add(path)
    files.update((ROOT / 'deliver/section-audits').glob('[0-9][0-9]-*/section-*.lean'))
    source_root = ROOT / '.scratch/rh-certification/source/grh-compact'
    for check in json.loads((ROOT / 'work/phase8/declaration-locations.json').read_text())['checks']:
        files.add(source_root / check['file'])
    for name in ['lake-manifest.json', 'lakefile.toml', 'lakefile.lean', 'lean-toolchain']:
        if (source_root / name).is_file():
            files.add(source_root / name)
    for name in ['chktex', 'chktexrc']:
        files.add(ROOT / '.scratch/phase8/chktex-build' / name)
    for relative, source in {
        'completed-build.log': ROOT / 'work/rh-certification/build-after-capacity.log',
        'first-quota-failure.log': ROOT / 'work/rh-certification/build-quota-failure.log',
        'resumed-quota-failure.log': ROOT / 'work/rh-certification/build-resumed-quota-failure.log',
        'axioms.log': ROOT / 'deliver/rh-certification/logs/axioms.log',
        'global-axioms.log': ROOT / 'deliver/rh-certification/logs/global-axioms.log',
        'axiom-validation.json': ROOT / 'deliver/rh-certification/axiom-validation.json',
        'build-summary.json': ROOT / 'work/rh-certification/package-summary.json',
    }.items():
        if source.is_file():
            files.add(OUT / 'logs/certification' / relative)
    gitcheck = subprocess.check_output(['git', '-C', str(source_root), 'rev-parse', 'HEAD'], text=True).strip()
    assert gitcheck == PIN, gitcheck
    return files


def materialize(files):
    # Certification history is copied into this package, never moved from its archive.
    certification = OUT / 'logs/certification'
    certification.mkdir(parents=True, exist_ok=True)
    copied = False
    copies = {
        'completed-build.log': ROOT / 'work/rh-certification/build-after-capacity.log',
        'first-quota-failure.log': ROOT / 'work/rh-certification/build-quota-failure.log',
        'resumed-quota-failure.log': ROOT / 'work/rh-certification/build-resumed-quota-failure.log',
        'axioms.log': ROOT / 'deliver/rh-certification/logs/axioms.log',
        'global-axioms.log': ROOT / 'deliver/rh-certification/logs/global-axioms.log',
        'axiom-validation.json': ROOT / 'deliver/rh-certification/axiom-validation.json',
        'build-summary.json': ROOT / 'work/rh-certification/package-summary.json',
    }
    for name, source in copies.items():
        if source.is_file():
            target = certification / name
            if not target.exists() or target.read_bytes() != source.read_bytes():
                shutil.copyfile(source, target)
    return files


def write_readme():
    validation = json.loads((OUT / 'VALIDATION.json').read_text())
    pages = ', '.join(f'{doc}.pdf ({validation["documents"][doc]["pages"]} pages)' for doc in DOCS)
    text = f'''# Phase 8: covolume bounds and critical-line statements

## Documents

{pages}. Each PDF is independently self-contained. The main paper is an analytical-number-theory exposition; `derivations.pdf` is a coherent supplement of local calculations and named mathematical inputs; `provenance.pdf` records verification and limitations; `referees.pdf` is the two-page note for expert referees.

The account is due to Levent Alpöge, with Claude. The package does not claim an independent expert referee's approval of the historical manuscript or a complete ordinary-mathematical reconstruction of all analytic and automorphic arguments. Those arguments are identified at their formal interfaces.

## What is verified

The complete compact Lean replay described in `provenance.pdf` is an existing successful certification of the exact pinned development, not a claim that this document-kit reran that full replay. Its commit is `{{pin}}`. Compact and companion axioms are checked separately. Twelve module-independent companions were recompiled under Lean 4.35.0 with the pinned Mathlib environment, yielding 92 axiom reports with no unexpected axiom and no `sorryAx`.

All four documents were generated and checked in this project. The validator measures fatal errors, reference and citation resolution, duplicate destinations, missing glyphs, rerun warnings, embedded Latin Modern fonts, abstract lengths and overfull boxes. ChkTeX has both unfiltered logs and a documented, scoped lint review. Exact declaration-name and source-line correspondence was checked at the pinned revision for all 45 entries.

## Rebuilding

From the directory into which this archive is unpacked:

```sh
bash work/phase8/build.sh
```

Requirements: Python 3, LuaLaTeX with the installed TeX Live packages, `pdfinfo`, `pdffonts`, `pdftotext`, and the specified Lean 4.35 toolchain with the pinned Mathlib build. A complete compact Lake environment is not included again in this ZIP; `work/phase8/verify_companions.py` can use one supplied through `GRH_CERTIFICATION_PROJECT`. The compact source subset included here is for the 45 declaration-location checks, not a substitute for the complete project or its cached Mathlib.

The Lean environment used by this project's verification is the successful compact checkout outside the archive. The toolchain remains in its previous isolated toolchain location and is not installed by the package. ChkTeX is included as the tested executable for this VM with its resource file and version report. On another platform, rebuild ChkTeX locally from its upstream sources and set `CHKTEX` to that executable.

`SOURCE_DATE_EPOCH` is fixed to the stated document date, and per-document trailer identifiers make PDF metadata independent of the extraction directory. The packaging script rebuilds from a clean extraction, compares the four resulting PDFs byte-for-byte with the delivered ones, and reruns the companion checks. Its report is `work/phase8/archive-validation.json` in the original workspace. `SHA256SUMS` covers every ZIP member; the ZIP's sidecar digest covers the archive itself.

## Limitations

The local grade record remains 24 EXPLAINED and 21 CHECKED, with no promotions. These are self-review exposition grades, not proof status or independent referee assessment. Exact comparisons with Montgomery and Vaughan Corollary 11.19 and Lemma 15.1 remain UNVERIFIED and are not replaced by bibliographic metadata. The successful formal build does not turn numerical illustrations into proofs of the underlying mathematical inputs or establish a new standalone elementary proof of RH or GRH.

The original certification, section-audit packages and other historical products are retained at their previous locations. Only delivery files and sources for this Phase 8 edition were written by this rewrite. No Prove2Me credentials, submissions or API writes were used.
'''
    (OUT / 'README.md').write_text(text.replace('{pin}', PIN))


def write_archive():
    files = materialize(files_for_archive())
    for path in files:
        assert path.is_file(), path
    entries = {str(path.relative_to(ROOT)): path.read_bytes() for path in files}
    entries['.scratch/rh-certification/source/grh-compact/.source-commit'] = (PIN + '\n').encode()
    checksums = ''.join(hashlib.sha256(entries[name]).hexdigest() + '  ' + name + '\n' for name in sorted(entries))
    (OUT / 'SHA256SUMS').write_text(checksums)
    entries['deliver/phase8/SHA256SUMS'] = checksums.encode()
    with zipfile.ZipFile(ARCHIVE, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(entries):
            info = zipfile.ZipInfo(name, REFORMATTED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, entries[name])
    sha = digest(ARCHIVE)
    (OUT / 'phase8.zip.sha256').write_text(sha + '  phase8.zip\n')
    print('ARCHIVE', ARCHIVE, 'members', len(entries), 'bytes', ARCHIVE.stat().st_size, 'sha256', sha)
    return entries, sha


def replay(entries, archive_sha):
    validation = json.loads((OUT / 'VALIDATION.json').read_text())
    scratch = ROOT / '.scratch/phase8'
    scratch.mkdir(parents=True, exist_ok=True)
    destination = Path(tempfile.mkdtemp(prefix='clean-replay-', dir=scratch))
    report = {'archive_sha256': archive_sha, 'destination': str(destination), 'checks': {}}
    try:
        with zipfile.ZipFile(ARCHIVE) as archive:
            assert archive.testzip() is None
            names = archive.namelist()
            assert len(names) == len(set(names)) == len(entries)
            for name in names:
                assert name in entries and not name.startswith('/') and '..' not in Path(name).parts
                assert archive.read(name) == entries[name]
            report['checks']['crc_and_exact_member_bytes'] = True
            for line in archive.read('deliver/phase8/SHA256SUMS').decode().splitlines():
                sha, name = line.split('  ', 1)
                assert hashlib.sha256(archive.read(name)).hexdigest() == sha, name
            report['checks']['sha256sums_all_members'] = True
            archive.extractall(destination)
        env = dict(os.environ)
        env['SOURCE_DATE_EPOCH'] = str(int(REPORT_TIME.timestamp()))
        env['PYTHONPATH'] = str(destination / 'work/phase8')
        env['GRH_CERTIFICATION_PROJECT'] = str(ROOT / '.scratch/rh-certification/source/grh-compact')
        binary = destination / '.scratch/phase8/chktex-build/chktex'
        binary.chmod(binary.stat().st_mode | stat.S_IXUSR)
        process = subprocess.run(['bash', 'work/phase8/build.sh'], cwd=destination, env=env,
                                 capture_output=True, text=True, timeout=1800)
        log = process.stdout + process.stderr
        (ROOT / 'work/phase8/archive-replay-build.log').write_text(log)
        (ROOT / 'work/phase8/archive-replay-environment.json').write_text(json.dumps({
            'command': ['bash', 'work/phase8/build.sh'],
            'cwd': str(destination), 'returncode': process.returncode,
            'configuration': 'Clean extracted inputs; original compact Lake environment only for companion elaboration.',
            'source_date_epoch': env['SOURCE_DATE_EPOCH'],
        }, indent=2) + '\n')
        assert process.returncode == 0, process.returncode
        for document in DOCS:
            target = destination / 'deliver/phase8' / f'{document}.pdf'
            assert target.is_file(), target
            report['checks'][f'{document}_pdf_byte_identical'] = target.read_bytes() == (OUT / f'{document}.pdf').read_bytes()
            assert report['checks'][f'{document}_pdf_byte_identical'], document
        fresh = json.loads((destination / 'work/phase8/companions-lean4.35/validation.json').read_text())
        previous = json.loads((ROOT / 'work/phase8/companions-lean4.35/validation.json').read_text())
        assert fresh['counts'] == previous['counts'] == {'companions': 12, 'axiom_reports': 92, 'unexpected_axiom_reports': 0}
        assert fresh['environment']['lean'] == previous['environment']['lean']
        for record in fresh['companions']:
            assert (destination / 'work/phase8/companions-lean4.35' / (record['section'] + '.log')).read_bytes() == \
                   (ROOT / 'work/phase8/companions-lean4.35' / (record['section'] + '.log')).read_bytes(), record['section']
        report['checks']['twelve_companions_with_92_matching_axiom_reports'] = True
        replayed_validation = json.loads((destination / 'deliver/phase8/VALIDATION.json').read_text())
        assert replayed_validation['passed'] is True
        report['checks']['clean_document_validation'] = True
        report['passed'] = True
        shutil.rmtree(destination)
        report['destination_removed_after_success'] = True
    except Exception as exc:
        report['passed'] = False
        report['error'] = f'{type(exc).__name__}: {exc}'
    (ROOT / 'work/phase8/archive-validation.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))
    assert report['passed'], report


if __name__ == '__main__':
    import datetime
    REPORT_TIME = datetime.datetime(2026, 12, 17, tzinfo=datetime.timezone.utc)
    record = write_readme()
    entry_data, sha = write_archive()
    replay(entry_data, sha)
