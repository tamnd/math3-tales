"""A rough width, in points, of a displayed formula in the PDF.

It adds up average widths of letters, signs and spaces. It was compared with the widths that LaTeX reports for
three wide formulas of T1, and they differed by up to 15 points. The release measures the real width.
"""

import re

LIMIT, BOX_LIMIT = 362, 345  # above this, a formula in the text or in the box of the secret leaves the page too far

TOK = re.compile(r"\\[a-zA-Z]+|\\.|[{}^_&]|\s+|.", re.S)
REL = set(
    "equiv le ge leq geq ne neq approx sim simeq cong in notin subset subseteq supset mid to rightarrow mapsto parallel perp ll gg propto leftarrow".split()
)
LONG = {
    "iff": 30,
    "Longleftrightarrow": 24,
    "Longrightarrow": 22,
    "Rightarrow": 16,
    "Leftrightarrow": 16,
    "implies": 28,
    "longrightarrow": 22,
    "longmapsto": 22,
}
BIN = set("cdot times pm mp cup cap circ div wedge vee oplus otimes ast setminus".split())
SP = {"quad": 10, "qquad": 20, ",": 1.7, ";": 2.8, ":": 2.2, "!": -1.7, " ": 3.3}
BIG = {"sum": 14.4, "prod": 12.8, "int": 8, "oint": 8, "bigcup": 11, "bigcap": 11, "bigoplus": 15}
OPS = set("log ln sin cos tan cot sec csc arctan arcsin arccos exp lim max min sup inf det dim ker gcd deg arg Pr sinh cosh tanh limsup liminf".split())
NONE = set(
    "displaystyle textstyle left right big Big bigl bigr Bigl Bigr bigg Bigg biggl biggr Biggl Biggr limits nolimits bigm Bigm scriptstyle middle".split()
)
WRAP = set(
    (
        "mathbb mathbf mathrm mathcal mathsf mathfrak mathit text textbf operatorname overline underline hat bar vec tilde widehat "
        "widetilde dot ddot boldsymbol textit boxed phantom overbrace underbrace mathop mathscr emph"
    ).split()
)


def group(t, i):
    """The tokens of the argument that starts at i, and the place after it."""
    while i < len(t) and t[i].isspace():
        i += 1
    if i >= len(t):
        return [], i
    if t[i] != "{":
        return [t[i]], i + 1
    d, j = 1, i + 1
    while j < len(t) and d:
        d += (t[j] == "{") - (t[j] == "}")
        j += 1
    return t[i + 1 : j - 1], j


def width(t, text=False):
    """The width of a list of tokens."""
    w = 0
    i = 0
    while i < len(t):
        c = t[i]
        i += 1
        if c.isspace():
            w += 3 if text else 0
            continue
        if c in "{}":
            continue
        if c in "^_":
            a, i = group(t, i)
            x = 0.72 * width(a)
            while i < len(t) and t[i].isspace():
                i += 1
            if i < len(t) and t[i] in "^_":
                b, i = group(t, i + 1)
                x = max(x, 0.72 * width(b))
            w += x
            continue
        if c[0] == "\\" and len(c) > 1:
            n = c[1:]
            if n in ("frac", "dfrac", "tfrac", "binom"):
                a, i = group(t, i)
                b, i = group(t, i)
                w += max(width(a), width(b)) * (0.72 if n == "tfrac" else 1) + (2.4 if n != "binom" else 12)
            elif n == "pmod":
                a, i = group(t, i)
                w += 47 + width(a)
            elif n == "bmod":
                w += 26
            elif n == "sqrt":
                w += 8
            elif n in ("substack",):
                a, i = group(t, i)
                w += width(a)
            elif n in WRAP:
                a, i = group(t, i)
                w += width(a, n.startswith("text") or n == "operatorname")
            elif n in NONE:
                pass
            elif n in ("begin", "end"):
                a, i = group(t, i)
            elif n in SP:
                w += SP[n]
            elif n in REL:
                w += 13.3
            elif n in LONG:
                w += LONG[n]
            elif n in BIN:
                w += 7.2 if n == "cdot" else 12
            elif n in BIG:
                w += BIG[n] + 1.7
            elif n in OPS:
                w += 5 * len(n) + 1.7
            elif n in ("dots", "ldots", "cdots"):
                w += 13
            else:
                w += 6
        elif c in "=<>":
            w += 13.3
        elif c in "+-":
            w += 12.2
        elif c.isdigit():
            w += 5
        elif c in ",;":
            w += 4.4
        elif c in "()[]|/":
            w += 3.7
        elif c in ".!:'":
            w += 3
        elif c == "&":
            pass
        else:
            w += (4.8 if text else 5.6) if c.islower() else 7.5
    return w


def lines(f):
    """The lines of a displayed formula. One with a matrix or with cases gives nothing: it has columns."""
    if re.search(r"\\begin\{(?!aligned|gathered|align|split)", f):
        return []
    return re.split(r"\\\\(?:\[[^\]]*\])?", f)


def displays(text):
    """Each line of each displayed formula: its line number, its width and its limit."""
    for match in re.finditer(r"\$\$(.+?)\$\$", text, re.S):
        start = text.rfind("\n", 0, match.start()) + 1
        limit = BOX_LIMIT if text[start] == ">" else LIMIT
        for line in lines(re.sub(r"\n> ?", "\n", match[1])):
            yield text.count("\n", 0, match.start()) + 1, width(TOK.findall(line)), limit
