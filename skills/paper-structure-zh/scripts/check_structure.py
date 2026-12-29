"""Check the structure of a plain Markdown manuscript excerpt. Python 3.10+."""
import argparse
from pathlib import Path
import re
import sys

HEADINGS = {
    "摘要": "abstract", "abstract": "abstract",
    "引言": "introduction", "introduction": "introduction",
    "结论": "conclusion", "conclusion": "conclusion", "conclusions": "conclusion",
}
EXPECTED = {"abstract": 1, "introduction": 5, "conclusion": 1}
INTRO = "In this paper,"


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n[ \t]*\n+", text) if p.strip()]


def sentences(text):
    # Plain prose only. Protect common abbreviations and internal decimal points.
    clean = re.sub(r"\b(?:e\.g|i\.e|et al|Fig|Eq|Dr|Prof|Sec|Ref)\.",
                   lambda m: m[0].replace(".", "_"), text, flags=re.I)
    ends = list(re.finditer(r'''(?:[。！？!?]+|\.+(?=[”’"')\]]*(?:\s|$)))[”’"')\]]*''', clean))
    return len(ends), bool(ends and not clean[ends[-1].end():].strip())


def content_checks(abstract, introduction):
    errors = []
    # Review literal numbers and common written quantities. Identifiers may trigger a warning.
    numeric = (r"\d|[%％‰]|百分之|[零〇一二两三四五六七八九十百千万亿]+(?:倍|次|个|台|组|秒|小时|毫米|样本)"
               r"|\b(?:zero|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|percent)\b")
    if re.search(numeric, abstract.replace(r"\%", "%"), flags=re.I):
        errors.append("abstract: review numerical value / 摘要请删去具体数值")
    formula = (r"(?<!\\)\$|(?<!\\)\\[\[(]|\\begin\s*\{(?:equation|align|gather|math|displaymath|multline)"
               r"|[=≤≥≈∑∫]|\\(?:frac|sum|int|sqrt)\b")
    if re.search(formula, introduction):
        errors.append("introduction: review formula / 引言请改用文字")
    return errors


def inspect(text):
    errors = []
    data = {}
    parts = re.split(r"^##[ \t]+([^\n]+)$", text, flags=re.M)
    for name, content in zip(parts[1::2], parts[2::2]):
        section = HEADINGS.get(name.strip().casefold())
        if section:
            if section in data:
                errors.append(f"{section}: duplicate heading")
            data[section] = paragraphs(content)
    errors += content_checks(" ".join(data.get("abstract", [])), " ".join(data.get("introduction", [])))
    for i, line in enumerate(text.splitlines(), 1):
        if re.search(r"[?？]", line):
            errors.append(f"line {i}: review question mark / 请核对问号")
    for section, expected in EXPECTED.items():
        if section not in data:
            errors.append(f"{section}: missing heading")
            continue
        block = data[section]
        if len(block) != expected:
            errors.append(f"{section}: expected {expected} paragraph(s), found {len(block)}")
        if section == "abstract":
            count, complete = sentences(" ".join(block))
            if count != 6 or not complete:
                errors.append(f"abstract: expected 6 complete sentences, found {count} endings")
        else:
            index = 3 if section == "introduction" else 0
            if len(block) > index and not re.match(r"^In this paper,\s*(?!\s)[^\s.…。]", block[index]):
                errors.append(f"{section} paragraph {index+1}: begin with {INTRO} and continue in prose")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        errors = inspect(args.file.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("OK | 6 sentences | 5 paragraphs | 1 paragraph | 2 openings | no flagged numbers, formulas or question marks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
