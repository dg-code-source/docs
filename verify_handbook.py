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


def check_split_sync(root: Path) -> list[str]:
    """Verify Part I and Parts V-VI in llm-2026-complete.md match split files."""
    comp_path = root / "llm-2026-complete.md"
    news_path = root / "llm-news-2026.md"
    hb_path = root / "llm-extended-handbook.md"
    for p in (comp_path, news_path, hb_path):
        if not p.is_file():
            return [f"Missing file for sync check: {p}"]
    comp = comp_path.read_text(encoding="utf-8").splitlines()
    news = news_path.read_text(encoding="utf-8").splitlines()
    hb = hb_path.read_text(encoding="utf-8").splitlines()
    errors: list[str] = []
    try:
        p1_start = comp.index("# Part I — Major LLM News — 2026")
        p1_end = comp.index("## Practical companion to Part I (Parts V–VI)")
        p5_start = comp.index('<a id="part5"></a>')
    except ValueError as exc:
        return [f"Sync boundary missing in {comp_path.name}: {exc}"]
    if comp[p1_start + 1 : p1_end - 2] != [""] + news[2:] + [""]:
        errors.append("Part I in llm-2026-complete.md diverges from llm-news-2026.md")
    if comp[p5_start:] != hb[43:]:
        errors.append("Parts V-VI in llm-2026-complete.md diverge from llm-extended-handbook.md")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument(
        "--check-sync",
        action="store_true",
        help="Verify llm-2026-complete.md Part I and Parts V-VI match split editions.",
    )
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
    if args.check_sync:
        sync_errors = check_split_sync(Path(args.files[0]).resolve().parent)
        for err in sync_errors:
            print(f"sync: {err}")
        if not sync_errors:
            print("sync: llm-2026-complete.md matches llm-news-2026.md and llm-extended-handbook.md")
        failures += len(sync_errors)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
