#!/usr/bin/env python3
"""Simple SVG diagram builder for the review package (no external dependencies).

Each diagram is boxes on a grid (column, row) plus arrows between them.
Output goes to docs/review-package/diagrams/*.svg and is referenced from Markdown.
Called automatically by build_pdf.py; can also run alone: python3 build/diagrams.py
"""
from __future__ import annotations

import html
import pathlib
import textwrap

OUT = pathlib.Path(__file__).resolve().parents[1] / "diagrams"

STYLES = {
    # kind: (fill, stroke, text, dash)
    "step": ("#e8f3ee", "#0b6e4f", "#0f172a", None),
    "actor": ("#e6edf7", "#3b5b92", "#0f172a", None),
    "good": ("#d6f0e0", "#1d8a4f", "#0f172a", None),
    "bad": ("#fde7e7", "#c0392b", "#0f172a", None),
    "warn": ("#fff4d6", "#c9a227", "#0f172a", None),
    "note": ("#f8fafc", "#94a3b8", "#334155", "4 3"),
    "core": ("#0b3d2e", "#0b3d2e", "#ffffff", None),
}
CHAR_W = 5.9
LINE_H = 14


class Diagram:
    def __init__(self, name: str, title: str, col_w: int = 190, row_h: int = 96, box_w: int | None = None, pad: int = 18):
        self.name, self.title = name, title
        self.col_w, self.row_h, self.pad = col_w, row_h, pad
        self.box_w = box_w or col_w - 44
        self.nodes: dict[str, dict] = {}
        self.edges: list[dict] = []
        self.labels: list[tuple[float, float, str]] = []

    def node(self, key: str, col: float, row: float, text: str, kind: str = "step", w: int | None = None) -> None:
        width = w or self.box_w
        wrap = max(8, int((width - 16) / CHAR_W))
        lines: list[str] = []
        for part in text.split("\n"):
            lines.extend(textwrap.wrap(part, wrap) or [""])
        height = max(44, len(lines) * LINE_H + 18)
        cx = self.pad + col * self.col_w + self.box_w / 2
        cy = 46 + self.pad + row * self.row_h + 24
        self.nodes[key] = dict(x=cx - width / 2, y=cy - height / 2, w=width, h=height, cx=cx, cy=cy, lines=lines, kind=kind)

    def edge(self, a: str, b: str, label: str = "", route: str = "auto", dash: bool = False) -> None:
        self.edges.append(dict(a=a, b=b, label=label, route=route, dash=dash))

    # --- geometry -------------------------------------------------
    def _points(self, e: dict) -> tuple[list[tuple[float, float]], tuple[float, float]]:
        a, b = self.nodes[e["a"]], self.nodes[e["b"]]
        route = e["route"]
        if route == "auto":
            if abs(a["cy"] - b["cy"]) < 4:
                route = "h"
            elif abs(a["cx"] - b["cx"]) < 4:
                route = "v"
            else:
                route = "l"
        if route == "h":
            right = b["cx"] > a["cx"]
            p1 = (a["x"] + a["w"], a["cy"]) if right else (a["x"], a["cy"])
            p2 = (b["x"], b["cy"]) if right else (b["x"] + b["w"], b["cy"])
            pts = [p1, p2]
        elif route == "v":
            down = b["cy"] > a["cy"]
            p1 = (a["cx"], a["y"] + a["h"]) if down else (a["cx"], a["y"])
            p2 = (b["cx"], b["y"]) if down else (b["cx"], b["y"] + b["h"])
            pts = [p1, p2]
        elif route == "l":  # keluar horizontal dari a, masuk vertikal ke b
            right = b["cx"] > a["cx"]
            p1 = (a["x"] + a["w"], a["cy"]) if right else (a["x"], a["cy"])
            down = b["cy"] > a["cy"]
            p3 = (b["cx"], b["y"]) if down else (b["cx"], b["y"] + b["h"])
            pts = [p1, (b["cx"], a["cy"]), p3]
        elif route == "lv":  # keluar vertikal dari a, masuk horizontal ke b
            down = b["cy"] > a["cy"]
            p1 = (a["cx"], a["y"] + a["h"]) if down else (a["cx"], a["y"])
            right = b["cx"] > a["cx"]
            p3 = (b["x"], b["cy"]) if right else (b["x"] + b["w"], b["cy"])
            pts = [p1, (a["cx"], b["cy"]), p3]
        elif route == "wrap":  # turun, geser ke kiri/kanan di antara dua baris, turun lagi
            p1 = (a["cx"], a["y"] + a["h"])
            p3 = (b["cx"], b["y"])
            midy = (p1[1] + p3[1]) / 2
            pts = [p1, (p1[0], midy), (p3[0], midy), p3]
        else:  # straight
            right = b["cx"] > a["cx"]
            p1 = (a["x"] + a["w"], a["cy"]) if right else (a["x"], a["cy"])
            p2 = (b["x"], b["cy"]) if right else (b["x"] + b["w"], b["cy"])
            pts = [p1, p2]
        mid = pts[len(pts) // 2] if len(pts) % 2 == 1 else ((pts[len(pts) // 2 - 1][0] + pts[len(pts) // 2][0]) / 2, (pts[len(pts) // 2 - 1][1] + pts[len(pts) // 2][1]) / 2)
        return pts, mid

    # --- render ---------------------------------------------------
    def svg(self) -> str:
        shift = self.pad - min(n["x"] for n in self.nodes.values())
        if shift > 0:
            for n in self.nodes.values():
                n["x"] += shift
                n["cx"] += shift
        max_x = max(n["x"] + n["w"] for n in self.nodes.values()) + self.pad
        max_y = max(n["y"] + n["h"] for n in self.nodes.values()) + self.pad
        width, height = max(max_x, 420), max_y
        out = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" width="{width:.0f}" height="{height:.0f}" font-family="DejaVu Sans, Arial, sans-serif">',
            '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker></defs>',
            f'<rect width="{width:.0f}" height="{height:.0f}" fill="#ffffff"/>',
            f'<text x="{self.pad}" y="26" font-size="13" font-weight="700" fill="#0b3d2e">{html.escape(self.title)}</text>',
        ]
        for e in self.edges:
            pts, mid = self._points(e)
            d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            dash = ' stroke-dasharray="5 4"' if e["dash"] else ""
            out.append(f'<path d="{d}" fill="none" stroke="#475569" stroke-width="1.5"{dash} marker-end="url(#ar)"/>')
            seg = abs(pts[-1][0] - pts[0][0]) + abs(pts[-1][1] - pts[0][1])
            if e["label"] and seg > len(e["label"]) * 5.3 + 24:
                lw = len(e["label"]) * 5.3 + 10
                out.append(f'<rect x="{mid[0] - lw / 2:.1f}" y="{mid[1] - 8:.1f}" width="{lw:.1f}" height="15" rx="3" fill="#ffffff" fill-opacity="0.95"/>')
                out.append(f'<text x="{mid[0]:.1f}" y="{mid[1] + 3:.1f}" font-size="9.5" fill="#334155" text-anchor="middle">{html.escape(e["label"])}</text>')
        for n in self.nodes.values():
            fill, stroke, color, dash = STYLES[n["kind"]]
            dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
            out.append(f'<rect x="{n["x"]:.1f}" y="{n["y"]:.1f}" width="{n["w"]}" height="{n["h"]:.1f}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.4"{dash_attr}/>')
            top = n["y"] + (n["h"] - len(n["lines"]) * LINE_H) / 2 + 10.5
            for i, line in enumerate(n["lines"]):
                weight = "700" if (i == 0 and n["kind"] in ("core",)) else "400"
                out.append(f'<text x="{n["cx"]:.1f}" y="{top + i * LINE_H:.1f}" font-size="10.8" fill="{color}" font-weight="{weight}" text-anchor="middle">{html.escape(line)}</text>')
        out.append("</svg>")
        return "\n".join(out)

    def write(self) -> pathlib.Path:
        OUT.mkdir(parents=True, exist_ok=True)
        path = OUT / f"{self.name}.svg"
        path.write_text(self.svg(), encoding="utf-8")
        return path

def build_all() -> list[pathlib.Path]:
    """Define project diagrams here, one block per diagram. Reference from Markdown with: ![alt](diagrams/name.svg)."""
    made: list[pathlib.Path] = []

    # Example: a simple flow. Replace with project flows.
    # kind: step | actor | good | bad | warn | note | core ; route: auto | h | v | l | lv | straight
    d = Diagram("example-flow", "Example three-step flow", col_w=200, row_h=100, box_w=176)
    d.node("a", 0, 0, "1. Actor does something", "actor")
    d.node("b", 1, 0, "2. System processes", "step")
    d.node("c", 2, 0, "3. Final result", "good")
    d.edge("a", "b")
    d.edge("b", "c")
    made.append(d.write())

    return made


if __name__ == "__main__":
    for path in build_all():
        print(path)
