#!/usr/bin/env python3
"""Verify fenced Python syntax, anchors/links, and table shape in Markdown.

Usage: python3 verify_handbook.py llm-2026-complete.md
Exit code 0 = no issues, 1 = issues found. Compiles Python blocks; does not run them.
"""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

ANCHOR_RE = re.compile(r"""<a\s+[^>]*\bid=["']([^"']+)["']""")
LINK_RE = re.compile(r"\[[^\]]*\]\(#([^)\s]+)\)")
SEP_CELL = re.compile(r"^:?-{3,}:?$")


def python_blocks(text: str):
    in_fence = False
    lang = ""
    buf = []
    start = 0
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not in_fence:
            m = re.match(r"^```([A-Za-z0-9_+-]*)\s*$", stripped)
            if m:
                in_fence = True
                lang = m.group(1).lower()
                buf = []
                start = lineno + 1
        else:
            if stripped.startswith("```"):
                if lang in ("python", "py"):
                    yield start, "\n".join(buf)
                in_fence = False
            else:
                buf.append(line)
    if in_fence and lang in ("python", "py"):
        yield start, "\n".join(buf)


def split_row(row: str):
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|") and not row.endswith("\\|"):
        row = row[:-1]
    cells, cur = [], []
    in_code = False
    i = 0
    while i < len(row):
        ch = row[i]
        if ch == "\\" and i + 1 < len(row):
            cur.append(row[i + 1])
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
            cur.append(ch)
        elif ch == "|" and not in_code:
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    cells.append("".join(cur).strip())
    return cells


def prose_lines(text: str):
    """Blank out fenced code so anchors/links/tables outside code are checked."""
    out = []
    in_fence = False
    for line in text.splitlines():
        s = line.strip()
        if not in_fence:
            if s.startswith("```"):
                in_fence = True
                out.append("")
            else:
                out.append(line)
        else:
            if s.startswith("```"):
                in_fence = False
            out.append("")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    args = ap.parse_args()
    failures = 0
    for filename in args.files:
        path = Path(filename)
        text = path.read_text(encoding="utf-8")
        errors = []

        py_count = 0
        for start, src in python_blocks(text):
            py_count += 1
            try:
                compile(src, f"{path}:python@{start}", "exec")
            except SyntaxError as exc:
                errors.append(f"Python syntax error at fence line {start}: {exc}")

        lines = prose_lines(text)
        anchors = {}
        for lineno, line in enumerate(lines, 1):
            for name in ANCHOR_RE.findall(line):
                if name in anchors:
                    errors.append(
                        f"Duplicate anchor '{name}' at lines {anchors[name]} and {lineno}"
                    )
                else:
                    anchors[name] = lineno

        links = {}
        for lineno, line in enumerate(lines, 1):
            for target in LINK_RE.findall(line):
                links.setdefault(target, []).append(lineno)
        missing = sorted(t for t in links if t not in anchors)

        table_count = 0
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.lstrip().startswith("|") and i + 1 < len(lines):
                sep_cells = split_row(lines[i + 1])
                if sep_cells and all(SEP_CELL.match(c) for c in sep_cells):
                    table_count += 1
                    expected = len(sep_cells)
                    header_cells = split_row(line)
                    if len(header_cells) != expected:
                        errors.append(
                            f"Table header at line {i + 1}: {len(header_cells)} cells, "
                            f"separator has {expected}"
                        )
                    j = i + 2
                    while j < len(lines) and lines[j].lstrip().startswith("|"):
                        ncols = len(split_row(lines[j]))
                        if ncols != expected:
                            errors.append(
                                f"Table row at line {j + 1}: {ncols} cells, expected {expected}"
                            )
                        j += 1
                    i = j
                    continue
            i += 1

        for err in errors[:100]:
            print(f"{path}: {err}")
        if len(errors) > 100:
            print(f"{path}: ... {len(errors) - 100} more errors")
        print(
            f"{path}: {py_count} Python blocks, {len(anchors)} anchors, "
            f"{len(links)} internal link targets ({len(missing)} missing), "
            f"{table_count} tables, {len(errors)} errors"
        )
        # Report missing links for this file; cross-file links are not supported.
        if missing:
            print(f"  Missing link targets: {', '.join(missing[:50])}")
        failures += len(errors) + len(missing)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
