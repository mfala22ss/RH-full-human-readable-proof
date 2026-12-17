"""Conservative conversion of inherited mathematical prose to LaTeX.

Mathematics and verbatim regions are copied unchanged. No edit is made to a
source statement or to an expression inside mathematics.
"""
import re

GREEK = {
    **{c: chr(92) + name for c, name in {
        'α':'alpha','β':'beta','γ':'gamma','δ':'delta','ε':'varepsilon','ζ':'zeta',
        'η':'eta','θ':'theta','ι':'iota','κ':'kappa','λ':'lambda','μ':'mu','ν':'nu',
        'ξ':'xi','π':'pi','ρ':'rho','σ':'sigma','τ':'tau','υ':'upsilon','φ':'varphi',
        'χ':'chi','ψ':'psi','ω':'omega','Γ':'Gamma','Δ':'Delta','Θ':'Theta',
        'Λ':'Lambda','Ξ':'Xi','Π':'Pi','Σ':'Sigma','Φ':'Phi','Ψ':'Psi','Ω':'Omega',
        'ϑ':'vartheta','ϖ':'varpi','ϕ':'phi','ς':'varsigma','∂':'partial',
    }.items()},
    '∞':r'\infty','∑':r'\sum','∏':r'\prod','√':r'\surd','·':r'\cdot','×':r'\times',
    '−':'-','±':r'\pm','≤':r'\le','≥':r'\ge','≠':r'\ne','∈':r'\in','∉':r'\notin',
    '≈':r'\approx','≅':r'\cong','∼':r'\sim','↦':r'\mapsto','→':r'\to',
    '⟶':r'\longrightarrow','⊕':r'\oplus','⊗':r'\otimes','ℓ':r'\ell',
    'ℂ':r'\mathbb C','ℝ':r'\mathbb R','ℚ':r'\mathbb Q','ℕ':r'\mathbb N',
    'ℤ':r'\mathbb Z','∅':r'\varnothing',
}


def _span(text, start, opener, close):
    """End of an unescaped math span, or None if it is not a delimiter."""
    if opener.startswith('\\'):
        j = start + len(opener)
    else:
        j = start + len(opener)
    while True:
        j = text.find(close, j)
        if j < 0:
            return None
        slashes = 0
        k = j - 1
        while k >= 0 and text[k] == '\\':
            slashes += 1
            k -= 1
        if slashes % 2 == 0:
            return j + len(close)
        j += len(close)


def segments(text):
    """Yield ('math', text) or ('prose', text), preserving all input."""
    start = 0
    i = 0
    while i < len(text):
        if text.startswith(('\\begin{verbatim}', '\\begin{Verbatim}'), i):
            endname = '\\end{' + text[i + 7:text.index('}', i) + 1]
            end = text.index(endname, i) + len(endname)
            if start < i:
                yield 'prose', text[start:i]
            yield 'math', text[i:end]
            start = i = end
            continue
        found = None
        for opener, close in (('$$', '$$'), ('\\[', '\\]'), ('\\(', '\\)'), ('$', '$')):
            if text.startswith(opener, i) and (i == 0 or text[i - 1] != '\\'):
                found = (opener, close)
                break
        if found is None:
            i += 1
            continue
        end = _span(text, i, *found)
        if end is None:
            raise ValueError('Unclosed mathematical delimiter at character %d: %r' % (i, text[max(0,i-70):i+100]))
        if start < i:
            yield 'prose', text[start:i]
        yield 'math', text[i:end]
        start = i = end
    if start < len(text):
        yield 'prose', text[start:]


def convert_ordinary(text):
    """Place non-ASCII mathematical characters in math mode in ordinary prose."""
    output = []
    nonascii = set(GREEK)
    for kind, part in segments(text):
        if kind == 'math':
            output.append(part)
            continue
        i = 0
        while i < len(part):
            c = part[i]
            if c == '\\' and i + 1 < len(part):
                if part[i + 1].isalpha():
                    match = re.match(r'\\[A-Za-z@]+\*?', part[i:])
                    output.append(match.group(0))
                    i += len(match.group(0))
                else:
                    output.append(part[i:i+2])
                    i += 2
            elif c in nonascii:
                output.append('$' + GREEK[c] + '$')
                i += 1
            elif c in '_#%' and (i == 0 or part[i - 1] != '\\'):
                output.append('\\' + c)
                i += 1
            else:
                output.append(c)
                i += 1
    return ''.join(output)


def inline_code(match):
    content = match.group(1)
    content = content.translate(str.maketrans({
        '₀':'_0', '₁':'_1', '₂':'_2', '₃':'_3', '₄':'_4',
        '₅':'_5', '₆':'_6', '₇':'_7', '₈':'_8', '₉':'_9', 'ᵀ':r'^{\mathsf T}',
        '𝒥':r'\mathcal J', 'ℳ':r'\mathcal M', '𝔮':r'\mathfrak q',
    }))
    # Some original reports placed formulas in code backticks. They are
    # mathematics, not literal identifiers; preserve them in math mode.
    if re.search(r'(?<!\\)\\[A-Za-z]', content) or '^' in content:
        return '$' + content.replace(r'\_', '_') + '$'
    # Paths and long declaration names require legal line-break points.
    if '.lean' in content or len(content) > 25:
        return r'\nolinkurl{' + content.replace(r'\_', '_') + '}'
    content = convert_ordinary(content.replace(r'\_', '_'))
    return r'\texttt{' + content + '}'


def inherited_prose(text):
    """Convert the limited inline Markdown present in earlier derivations."""
    text = re.sub(r'`([^`\n]+)`', inline_code, text)
    text = re.sub(r'\*\*([^\n]+?)\*\*', r'\\textbf{\1}', text)
    text = text.replace('§', 'Section ')
    # Review headings are not mathematical substructure. A plain heading
    # avoids the amsthm \prevdepth interaction of run-in AMS headings.
    text = re.sub(r'\\(?:sub)*paragraph\{([^\n{}]*(?:\{[^{}]*\}[^{}]*)*)\}[ ]?',
                  r'\\calchead{\1}' + '\n', text)
    # Old reports' first generic derivation heading is redundant inside proof.
    text = re.sub(r'\\calchead\{[0-9. ]*(?:Step-by-step derivation|Verdict|Checks run and outputs)[^{}]*\}\s*', '', text, flags=re.I)
    # Remove an old report's internal source-map table, if retained as an input.
    text = re.sub(r'\\calchead\{(?:[0-9. ]*)?(?:Source map|References)\}\s*\|.*?(?=\\calchead|\Z)', '', text, flags=re.S)
    text = re.sub(r'\$\$(.*?)\$\$', lambda match: '\\[' + match.group(1) + '\\]', text, flags=re.S)
    ranges=[]
    for kind,part in segments(text):
        if kind=='prose':
            part=re.sub(r'(?<=\d)-(?=\d)', '--', part)
        ranges.append(part)
    text=''.join(ranges)
    return convert_ordinary(text)
