#!/usr/bin/env python3
"""Build the review-package PDF from the Markdown files in docs/review-package.

Usage (from the repository root):
    python3 -m pip install markdown weasyprint   # inside a virtualenv
    python3 docs/review-package/build/build_pdf.py

Part order is set by the PARTS list below. Output: docs/review-package/Review-Document-{{PROJECT_SLUG}}.pdf
"""
from __future__ import annotations

import datetime
import html
import pathlib
import re
import sys

import markdown

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import diagrams  # noqa: E402
from weasyprint import HTML

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Review-Document-{{PROJECT_SLUG}}.pdf"
TITLE = "Review Document {{PROJECT_NAME}}"
SUBTITLE = "Test server data · Decisions for the client · Test scenarios"
PARTS = [
    "00-introduction.md",
    "01-seeded-data.md",
    "02-decisions-for-client.md",
] + sorted(path.name for path in ROOT.glob("03-*.md"))
EXTENSIONS = ["tables", "fenced_code", "sane_lists", "toc", "attr_list"]


LIST_ITEM = re.compile(r"^\s*(?:[-*]|\d+\.) ")


def ensure_blank_line_before_lists(text: str) -> str:
    """Python-Markdown only recognizes a list when preceded by a blank line; sources often put a list directly under a paragraph."""
    out, in_code = [], False
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            in_code = not in_code
        if (
            not in_code
            and out
            and LIST_ITEM.match(line)
            and out[-1].strip() != ""
            and not LIST_ITEM.match(out[-1])
            and not out[-1].startswith((" ", "\t"))
        ):
            out.append("")
        out.append(line)
    return "\n".join(out)


WIDTHS = [
    (("No", "Do", "Expected result"), (6, 44, 50)),
    (("Action", "Expected result"), (42, 58)),
    (("Item", "Content"), (26, 74)),
    (("Tester", "Date", "Result", "Notes / findings"), (22, 16, 22, 40)),
]


def style_tables(html_text: str) -> str:
    """Give proportional column widths to tables whose header row matches a known signature; leave the rest automatic."""

    def fix(match: re.Match) -> str:
        table = match.group(0)
        headers = tuple(re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", table, flags=re.S))
        for signature, widths in WIDTHS:
            if headers[: len(signature)] == signature and len(headers) == len(signature):
                cols = "".join(f'<col style="width:{w}%">' for w in widths)
                return table.replace("<table>", f'<table class="fixed"><colgroup>{cols}</colgroup>', 1)
        return table

    return re.sub(r"<table>.*?</table>", fix, html_text, flags=re.S)


def render_part(path: pathlib.Path) -> str:
    text = path.read_text(encoding="utf-8")
    # Python-Markdown needs 4-space indentation for nested lists; sources use 2 spaces.
    text = re.sub(r"^( {2})(?=(?:[-*]|\d+\.) )", "    ", text, flags=re.M)
    text = ensure_blank_line_before_lists(text)
    md = markdown.Markdown(extensions=EXTENSIONS, extension_configs={"toc": {"permalink": False}})
    html_text = style_tables(md.convert(text))
    return html_text.replace("<li><strong>Your answer:</strong>", '<li class="answer"><strong>Your answer:</strong>')


def build_toc(body: str) -> str:
    items = re.findall(r'<h([12]) id="([^"]+)">(.*?)</h\1>', body, flags=re.S)
    out, level_open = ["<div class='toc'><h1 class='first'>Table of contents</h1><ul>"], False
    for level, anchor, title in items:
        clean = re.sub(r"<[^>]+>", "", title)
        if level == "1":
            if level_open:
                out.append("</ul></li>")
            out.append(f"<li><a href='#{anchor}'>{clean}</a><ul>")
            level_open = True
        else:
            out.append(f"<li><a href='#{anchor}'>{clean}</a></li>")
    if level_open:
        out.append("</ul></li>")
    out.append("</ul></div>")
    return "".join(out)


def main() -> int:
    missing = [name for name in PARTS if not (ROOT / name).is_file()]
    if missing:
        print("Missing files:", ", ".join(missing), file=sys.stderr)
        return 1

    diagrams.build_all()
    body = "\n".join(render_part(ROOT / name) for name in PARTS)
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    now = datetime.date.today()
    today = f"{now.day} {months[now.month - 1]} {now.year}"
    cover = (
        "<div class='cover'>"
        f"<h1>{html.escape(TITLE)}</h1><p>{html.escape(SUBTITLE)}</p>"
        f"<p class='meta'>Developer working document · prepared {today}<br>"
        "Source: docs/review-package (Markdown) · Rebuilt with build/build_pdf.py</p></div>"
    )
    document = (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        f"<title>{html.escape(TITLE)}</title></head><body>"
        f"{cover}{build_toc(body)}{body}</body></html>"
    )
    HTML(string=document, base_url=str(ROOT)).write_pdf(
        str(OUTPUT), stylesheets=[str(ROOT / "build" / "style.css")]
    )
    print(f"PDF built: {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
