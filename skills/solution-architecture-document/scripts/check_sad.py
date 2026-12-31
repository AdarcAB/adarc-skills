#!/usr/bin/env python3
"""Check the form of a SAD written from sad-template.md. Standard library only.

Usage: python check_sad.py SAD.md
Exit code: 0 no errors, 1 errors found, 2 the file could not be read.
"""
import re
import sys

SECTIONS = ["business", "information", "application", "technology", "security", "nfr"]
MARKER = re.compile(r"<!--\s*sad:([a-z.]+)\s*-->")
PLACEHOLDER = re.compile(r"<(?!!--|\s)(?!/?(?:br|sub|sup|details|summary|img|a|b|i|p|div|span)\b)[^<>\n]+>", re.I)
ID = re.compile(r"\b(?:INT|NFR|D|Q)-\d+\b")
FENCE = re.compile(r"^(```|~~~).*?^\1[^\n]*$", re.M | re.S)


def check(text):
    errors, warnings = [], []
    found = [(m.group(1), m.start(), m.end()) for m in MARKER.finditer(text)]
    names = [f[0] for f in found]

    expected = ["summary"]
    for s in SECTIONS:
        expected += [s, f"{s}.current", f"{s}.target"]
    expected.append("decisions")

    for name in expected:
        if names.count(name) == 0:
            errors.append(f"Missing marker: sad:{name}")
        elif names.count(name) > 1:
            errors.append(f"Marker used more than once: sad:{name}")
    if not errors and [n for n in names if n in expected] != expected:
        errors.append("The sections are not in the expected order")

    for i, (name, _, end) in enumerate(found):
        stop = found[i + 1][1] if i + 1 < len(found) else len(text)
        if "." not in name and name not in ("summary", "transition"):
            continue
        body = re.sub(r"^#+ .*$", "", text[end:stop], flags=re.M).strip()
        if not PLACEHOLDER.sub("", body).strip(" \n|-*:"):
            errors.append(f"Nothing written in: {name}")

    # Diagrams and code may contain <...> that is not template text
    prose = FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    for n, line in enumerate(prose.splitlines(), 1):
        # links and inline code are not template text either
        rest = re.sub(r"`[^`]*`|<https?://[^>]+>|<[^<>\s]+@[^<>\s]+>", "", line)
        if PLACEHOLDER.search(rest):
            warnings.append(f"Line {n}: template text left: {PLACEHOLDER.search(rest).group(0)[:60]}")

    # An ID is defined where it is the first cell in a table row
    defined = re.findall(r"^\|\s*((?:INT|NFR|D|Q)-\d+)\s*\|", prose, re.M)
    for i in sorted({d for d in defined if defined.count(d) > 1}):
        errors.append(f"ID defined more than once: {i}")
    for i in sorted(set(ID.findall(prose)) - set(defined)):
        errors.append(f"ID used but not defined: {i}")

    questions = []
    for row in re.findall(r"^\|\s*(Q-\d+\s*\|.*)\|\s*$", prose, re.M):
        cells = [c.strip() for c in row.split("|")]
        questions.append((cells[0], cells[1], cells[-1]))

    # The change log is the only table that starts its rows with a date
    head = re.findall(r"\b\d{4}-\d\d-\d\d\b", prose[:found[0][1]] if found else "")
    log = re.findall(r"^\|\s*(\d{4}-\d\d-\d\d)\s*\|", prose, re.M)
    if head and log and max(head) < max(log):
        warnings.append(f"The document says {max(head)} but the change log has {max(log)}")
    tbd = len(re.findall(r"\bTBD\b", prose))
    if tbd and not questions:
        warnings.append(f"{tbd} TBD in the text but no rows under open questions")
    return errors, warnings, questions, tbd


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Could not read the file: {e}")
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    errors, warnings, questions, tbd = check(text)
    for title, rows in (("Errors", errors), ("Warnings", warnings)):
        if rows:
            print(f"{title}:")
            print("\n".join(f"  - {r}" for r in rows))
    if questions:
        print("Questions and assumptions in the document:")
        print("\n".join(f"  - {i} [{status}]: {q}" for i, q, status in questions))
    print(f"{len(errors)} errors, {len(warnings)} warnings, {len(questions)} questions, {tbd} TBD")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
