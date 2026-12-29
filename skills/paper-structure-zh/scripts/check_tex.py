"""Review single-source LaTeX drafts using ordinary main and S-prefixed supplement numbering."""
import argparse
from collections import Counter
from pathlib import Path
import re
import runpy
import sys

helpers = runpy.run_path(str(Path(__file__).with_name("check_structure.py")))
EQ = r"\\eqref\{([^{}]+)\}"
CROSS = re.compile(r"\bEqs?\.\((S?\d+[a-z]?)\)(?:-\((S?\d+[a-z]?)\))?")
DISPLAY = re.compile(r"\\begin\{equation\}(.*?)\\end\{equation\}", re.S)


def clean(text):
    lines = [re.split(r"(?<!\\)%", line, maxsplit=1)[0] for line in text.splitlines()]
    return "\n".join(lines).split(r"\begin{document}")[-1].split(r"\end{document}")[0]


def section(text, name):
    start = re.search(r"\\section\*?\s*\{(?:" + name + r")\}", text, re.I)
    if not start:
        return ""
    body = re.split(r"\\(?:section\b|appendix\b|end\{document\})", text[start.end():], maxsplit=1)[0]
    return re.sub(r"\\label\{[^{}]+\}", "", body).strip()


def inspect(source, supplement=False, remote_numbers=None):
    text = clean(source)
    errors = []

    def warn(pos, message):
        errors.append(f"body line {1 + text.count(chr(10), 0, pos)}: {message}")

    if not supplement:
        abstract = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", text, re.S)
        intro = section(text, "Introduction|引言")
        end = section(text, "Conclusions?|结论")
        if abstract and intro and end:
            excerpt = f"## Abstract\n{abstract[1]}\n## Introduction\n{intro}\n## Conclusion\n{end}"
            errors.extend(e for e in helpers["inspect"](excerpt) if "question mark" not in e)
        else:
            errors.append("expected abstract environment and Introduction and Conclusion sections")
            errors.extend(helpers["content_checks"](abstract[1] if abstract else "", intro))

    labels = Counter(re.findall(r"\\label\{([^{}]+)\}", text))
    equations = set()
    for display in DISPLAY.finditer(text):
        tags = re.findall(r"\\label\{([^{}]+)\}", display[1])
        if len(tags) != 1:
            warn(display.start(), "give each displayed equation one label")
        equations.update(tags)
    for key, count in labels.items():
        if count > 1:
            errors.append(f"duplicate label: {key}")
    figures = {key for figure in re.findall(r"\\begin\{figure\*?\}(.*?)\\end\{figure\*?\}", text, re.S)
               for key in re.findall(r"\\label\{([^{}]+)\}", figure)}
    for ref in re.finditer(r"\\(eqref|ref)\{([^{}]+)\}", text):
        kind, key = ref.groups()
        if key not in labels:
            warn(ref.start(), f"unresolved local label {key}, type cross-document numbers by hand")
        before = text[:ref.start()]
        if kind == "eqref":
            if key not in equations:
                warn(ref.start(), f"expected local equation label {key}")
            single = before.endswith("Eq.") and not re.match("-" + EQ, text[ref.end():])
            first = before.endswith("Eqs.") and re.match("-" + EQ, text[ref.end():])
            last = re.search(r"Eqs\." + EQ + r"-$", before)
            if not (single or first or last):
                warn(ref.start(), "use Eq. for each separate reference and Eqs. for ranges")
        elif key in equations:
            warn(ref.start(), "use Eq. with eqref for a local equation")
        elif key in figures and not before.endswith("Fig."):
            warn(ref.start(), "use Fig. immediately before the figure reference")

    for ref in CROSS.finditer(text):
        if ref[0].startswith("Eqs.") != bool(ref[2]):
            warn(ref.start(), "reserve Eqs. for an inclusive range")
        for number in filter(None, ref.groups()):
            if number.startswith("S") == supplement:
                warn(ref.start(), f"local equation {number} needs eqref")
            elif remote_numbers is not None and number not in remote_numbers:
                warn(ref.start(), f"cross-document number {number} absent from target equation labels")
    patterns = [
        (r"(?<!\\)\\\[|\$\$|\\begin\{(?:equation\*|displaymath|(?:align|alignat|gather|multline|eqnarray|flalign)\*?)\}",
         "wrap centered math in equation"),
        (r"\bEquations?\s*(?=\\(?:eq)?ref|\()|\bEqs?\.(?:\([^)]*\)|\\eqref\{[^}]*\})\s+and\s+\(",
         "review equation reference style"),
        (r"\bFig(?:ure)?\.\s+(?:\\ref|\d)|\bFigure\s*(?:\\ref|\d)|\bFig\.\d",
         "use Fig. with a label reference"),
        (r"[?？]", "review question mark"),
        (r"\b(?:We do not claim|It does not)\b", "review defensive phrasing"),
        (r"\b[\w.-]+\.(?:tex|nb|m|py|csv|pdf)\b", "review visible filename"),
    ]
    visible = re.sub(r"\\(?:includegraphics|input|include)(?:\[[^\]]*\])?\{[^{}]*\}",
                     lambda m: " " * len(m[0]), text)
    for pattern, message in patterns:
        for hit in re.finditer(pattern, visible):
            warn(hit.start(), message)
    return errors


def numbers(path, source):
    aux = path.with_suffix(".aux")
    if not aux.exists():
        return None
    keys = {key for display in DISPLAY.findall(clean(source))
            for key in re.findall(r"\\label\{([^{}]+)\}", display)}
    pairs = re.findall(r"\\newlabel\{([^}]+)\}\{\{([^{}]+)\}", aux.read_text(encoding="utf-8-sig"))
    return {number for key, number in pairs if key in keys}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("main", type=Path)
    parser.add_argument("--supplement", type=Path)
    args = parser.parse_args()
    paths = [args.main] + ([args.supplement] if args.supplement else [])
    try:
        docs = [p.read_text(encoding="utf-8-sig") for p in paths]
        ids = [numbers(p, text) for p, text in zip(paths, docs)]
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    findings = []
    for i, text in enumerate(docs):
        other = ids[1-i] if len(ids) == 2 else None
        if CROSS.search(clean(text)) and other is None:
            print(f"{paths[i].name}: target AUX unavailable, verify cross-document numbers manually")
        findings.extend(f"{paths[i].name}: {item}" for item in inspect(text, bool(i), other))
    if findings:
        print("\n".join(findings), file=sys.stderr)
        return 1
    print("OK | no matching warnings | verify the meaning of each reference and the typeset pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
