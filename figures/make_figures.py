#!/usr/bin/env python3
"""Generate clean, print-ready SVG figures for The "Pro Enough" Guide to Sketching, Drawing & Painting.

Run:
    python3 figures/make_figures.py
"""
from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#64748b"
LIGHT_BG = "#f8fafc"
BORDER = "#cbd5e1"
BLUE = "#2563eb"
RED = "#dc2626"
GREEN = "#16a34a"
AMBER = "#d97706"


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" fill="{INK}">\n'
        f"  <defs>\n"
        f"    <style>\n"
        f"      text {{ font-family: {FONT}; }}\n"
        f"      .title {{ font-size: 14px; font-weight: 700; fill: {INK}; }}\n"
        f"      .sub {{ font-size: 11px; font-weight: 600; fill: {SLATE}; }}\n"
        f"      .lbl {{ font-size: 11.5px; font-weight: 600; }}\n"
        f"      .sm {{ font-size: 10px; fill: {SLATE}; }}\n"
        f"      .xs {{ font-size: 9.5px; fill: {MUTED}; }}\n"
        f"    </style>\n"
        f"{defs}\n"
        f"  </defs>\n"
        f'  <rect width="{w}" height="{h}" fill="#ffffff" rx="8"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def fig01_graphite_value_scale() -> str:
    """Graphite hardness chart (4H -> 6B) + 9-step grayscale value scale with light/shadow families."""
    w, h = 760, 340
    parts: list[str] = []

    # Top panel: Graphite Hardness Scale
    parts.append('<text x="24" y="28" class="title">A. Graphite Grading Scale (Hard / Light  &#8594;  Soft / Dark)</text>')
    grades = [
        ("4H", "#e2e8f0", "Hard, pale", "Guidelines"),
        ("2H", "#cbd5e1", "Light gray", "Block-in"),
        ("HB", "#94a3b8", "Balanced", "#2 pencil"),
        ("2B", "#64748b", "Rich dark", "Everyday"),
        ("4B", "#334155", "Deep velvet", "Shadows"),
        ("6B", "#1e293b", "Very soft", "Core darks"),
        ("8B", "#090d16", "Near black", "Accents"),
    ]
    x0, y0, bw, bh, gap = 24, 42, 96, 54, 6
    for i, (grade, col, desc, use) in enumerate(grades):
        x = x0 + i * (bw + gap)
        # Swatch box
        parts.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="6" fill="{col}" stroke="{BORDER}" stroke-width="1"/>')
        # Subtle hatched pencil stroke texture inside swatch
        stroke_col = "#ffffff" if i >= 4 else "#334155"
        opacity = "0.14" if i >= 4 else "0.12"
        for k in range(6):
            lx1 = x + 10 + k * 14
            parts.append(f'<line x1="{lx1}" y1="{y0+10}" x2="{lx1-6}" y2="{y0+bh-10}" stroke="{stroke_col}" stroke-opacity="{opacity}" stroke-width="2"/>')
        txt_col = "#ffffff" if i >= 3 else INK
        parts.append(f'<text x="{x + bw/2}" y="{y0 + 32}" text-anchor="middle" font-size="16" font-weight="700" fill="{txt_col}">{grade}</text>')
        parts.append(f'<text x="{x + bw/2}" y="{y0 + bh + 15}" text-anchor="middle" class="sm" font-weight="600">{desc}</text>')
        parts.append(f'<text x="{x + bw/2}" y="{y0 + bh + 29}" text-anchor="middle" class="xs">{use}</text>')

    # Arrow beneath top panel
    parts.append(f'<line x1="36" y1="142" x2="720" y2="142" stroke="{SLATE}" stroke-width="1.5"/>')
    parts.append(f'<polygon points="724,142 714,137 714,147" fill="{SLATE}"/>')
    parts.append(f'<text x="36" y="157" class="xs" font-weight="600">MORE CLAY (HARDER, HOLDS SHARP POINT, LIGHTER)</text>')
    parts.append(f'<text x="724" y="157" text-anchor="end" class="xs" font-weight="600">MORE GRAPHITE (SOFTER, SMUDGES EASIER, DARKER)</text>')

    # Bottom panel: 9-Step Value Scale
    parts.append('<text x="24" y="192" class="title">B. The 9-Step Value Scale (Grouped into Light &amp; Shadow Families)</text>')
    vals = [
        ("1", "#ffffff", "Paper white"),
        ("2", "#e5e7eb", "High light"),
        ("3", "#cbd5e1", "Light"),
        ("4", "#9ca3af", "Low light"),
        ("5", "#6b7280", "Midtone"),
        ("6", "#4b5563", "High dark"),
        ("7", "#374151", "Dark"),
        ("8", "#1f2937", "Low dark"),
        ("9", "#090d16", "Black"),
    ]
    vx0, vy0, vw, vh = 24, 206, 79, 58
    for i, (num, col, name) in enumerate(vals):
        x = vx0 + i * vw
        parts.append(f'<rect x="{x}" y="{vy0}" width="{vw}" height="{vh}" fill="{col}" stroke="#94a3b8" stroke-width="1"/>')
        tcol = "#ffffff" if i >= 4 else INK
        parts.append(f'<text x="{x + vw/2}" y="{vy0 + 35}" text-anchor="middle" font-size="16" font-weight="700" fill="{tcol}">{num}</text>')
        parts.append(f'<text x="{x + vw/2}" y="{vy0 + vh + 15}" text-anchor="middle" class="xs">{name}</text>')

    # Family brackets below value scale
    # Light family: steps 1-4
    lx1, lx2 = vx0 + 4, vx0 + 4 * vw - 4
    parts.append(f'<path d="M {lx1} 290 L {lx1} 298 L {lx2} 298 L {lx2} 290" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    parts.append(f'<text x="{(lx1+lx2)/2}" y="315" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE}">LIGHT FAMILY (Steps 1–4)</text>')
    parts.append(f'<text x="{(lx1+lx2)/2}" y="329" text-anchor="middle" class="xs">Highlights, lit planes, halftones</text>')

    # Mid pivot: step 5
    mx = vx0 + 4 * vw + vw / 2
    parts.append(f'<line x1="{mx}" y1="290" x2="{mx}" y2="303" stroke="{AMBER}" stroke-width="2"/>')
    parts.append(f'<text x="{mx}" y="317" text-anchor="middle" font-size="10.5" font-weight="700" fill="{AMBER}">PIVOT</text>')

    # Shadow family: steps 6-9
    sx1, sx2 = vx0 + 5 * vw + 4, vx0 + 9 * vw - 4
    parts.append(f'<path d="M {sx1} 290 L {sx1} 298 L {sx2} 298 L {sx2} 290" fill="none" stroke="{RED}" stroke-width="2"/>')
    parts.append(f'<text x="{(sx1+sx2)/2}" y="315" text-anchor="middle" font-size="11" font-weight="700" fill="{RED}">SHADOW FAMILY (Steps 6–9)</text>')
    parts.append(f'<text x="{(sx1+sx2)/2}" y="329" text-anchor="middle" class="xs">Core shadow, reflected light, occlusion, cast shadow</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig02_3d_primitives() -> str:
    """Four basic 3D building blocks + constructing a coffee mug and apple from primitives."""
    w, h = 760, 340
    defs = """
    <radialGradient id="sphGrad" cx="35%" cy="32%" r="65%">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="55%" stop-color="#cbd5e1"/>
      <stop offset="100%" stop-color="#64748b"/>
    </radialGradient>
    <linearGradient id="cylGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#e2e8f0"/>
      <stop offset="28%" stop-color="#f8fafc"/>
      <stop offset="72%" stop-color="#94a3b8"/>
      <stop offset="100%" stop-color="#64748b"/>
    </linearGradient>
    """
    parts: list[str] = []

    # Left panel: Four Primitives
    parts.append(f'<rect x="16" y="16" width="356" height="308" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    parts.append('<text x="32" y="40" class="title">1. The Four Building Blocks</text>')

    # Sphere (top left)
    cx, cy, r = 105, 112, 42
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#sphGrad)" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="14" fill="none" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="4,3"/>')
    parts.append(f'<ellipse cx="{cx}" cy="{cy}" rx="16" ry="{r}" fill="none" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="4,3"/>')
    parts.append(f'<text x="{cx}" y="172" text-anchor="middle" class="lbl">Sphere</text>')
    parts.append(f'<text x="{cx}" y="185" text-anchor="middle" class="xs">Fruit, heads, clouds</text>')

    # Cylinder (top right)
    tx, ty = 270, 74
    parts.append(f'<path d="M {tx-32} {ty} L {tx-32} {ty+74} A 32 11 0 0 0 {tx+32} {ty+74} L {tx+32} {ty} Z" fill="url(#cylGrad)" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<ellipse cx="{tx}" cy="{ty}" rx="32" ry="11" fill="#f1f5f9" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<ellipse cx="{tx}" cy="{ty+74}" rx="32" ry="11" fill="none" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="4,3"/>')
    parts.append(f'<line x1="{tx}" y1="{ty-14}" x2="{tx}" y2="{ty+88}" stroke="{RED}" stroke-width="1" stroke-dasharray="3,3"/>')
    parts.append(f'<text x="{tx}" y="172" text-anchor="middle" class="lbl">Cylinder</text>')
    parts.append(f'<text x="{tx}" y="185" text-anchor="middle" class="xs">Mugs, limbs, tree trunks</text>')

    # Box (bottom left)
    bx, by = 64, 224
    parts.append(f'<polygon points="{bx},{by} {bx+44},{by-16} {bx+86},{by-4} {bx+42},{by+12}" fill="#f1f5f9" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(f'<polygon points="{bx},{by} {bx+42},{by+12} {bx+42},{by+62} {bx},{by+50}" fill="#cbd5e1" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(f'<polygon points="{bx+42},{by+12} {bx+86},{by-4} {bx+86},{by+46} {bx+42},{by+62}" fill="#94a3b8" stroke="{INK}" stroke-width="1.5"/>')
    # Draw-through back edges
    parts.append(f'<line x1="{bx+44}" y1="{by-16}" x2="{bx+44}" y2="{by+34}" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3,3"/>')
    parts.append(f'<line x1="{bx}" y1="{by+50}" x2="{bx+44}" y2="{by+34}" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3,3"/>')
    parts.append(f'<line x1="{bx+86}" y1="{by+46}" x2="{bx+44}" y2="{by+34}" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3,3"/>')
    parts.append(f'<text x="106" y="303" text-anchor="middle" class="lbl">Box</text>')
    parts.append(f'<text x="106" y="316" text-anchor="middle" class="xs">Buildings, books, torso planes</text>')

    # Cone (bottom right)
    kx, ky = 270, 212
    parts.append(f'<path d="M {kx} {ky} L {kx-36} {ky+66} A 36 12 0 0 0 {kx+36} {ky+66} Z" fill="url(#cylGrad)" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<ellipse cx="{kx}" cy="{ky+66}" rx="36" ry="12" fill="none" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="4,3"/>')
    parts.append(f'<line x1="{kx}" y1="{ky-6}" x2="{kx}" y2="{ky+72}" stroke="{RED}" stroke-width="1" stroke-dasharray="3,3"/>')
    parts.append(f'<text x="{kx}" y="303" text-anchor="middle" class="lbl">Cone</text>')
    parts.append(f'<text x="{kx}" y="316" text-anchor="middle" class="xs">Funnels, pines, lampshades</text>')

    # Right panel: Everyday Objects Constructed from Primitives
    parts.append(f'<rect x="388" y="16" width="356" height="308" rx="8" fill="#ffffff" stroke="{BORDER}"/>')
    parts.append('<text x="404" y="40" class="title">2. Everyday Still Life = Combined Primitives</text>')
    parts.append('<text x="404" y="57" class="sm">Draw through hidden back edges (blue) &amp; centerline (red) first.</text>')

    # Tabletop plane line
    parts.append(f'<line x1="408" y1="248" x2="724" y2="248" stroke="{BORDER}" stroke-width="1.5"/>')

    # Coffee Mug (Cylinder + Ribbon Handle)
    mx, my = 482, 114
    # Centerline
    parts.append(f'<line x1="{mx}" y1="{my-22}" x2="{mx}" y2="{my+144}" stroke="{RED}" stroke-width="1.1" stroke-dasharray="4,3"/>')
    # Mug body
    parts.append(f'<path d="M {mx-44} {my} L {mx-40} {my+120} A 40 14 0 0 0 {mx+40} {my+120} L {mx+44} {my} Z" fill="#f8fafc" stroke="{INK}" stroke-width="2"/>')
    # Top rim outer and inner ellipse
    parts.append(f'<ellipse cx="{mx}" cy="{my}" rx="44" ry="14" fill="#e2e8f0" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'<ellipse cx="{mx}" cy="{my}" rx="38" ry="11" fill="#cbd5e1" stroke="{INK}" stroke-width="1.2"/>')
    # Hidden base ellipse & mid cross-contour
    parts.append(f'<ellipse cx="{mx}" cy="{my+120}" rx="40" ry="14" fill="none" stroke="{BLUE}" stroke-width="1.2" stroke-dasharray="4,3"/>')
    parts.append(f'<path d="M {mx-42} {my+60} A 42 14 0 0 0 {mx+42} {my+60}" fill="none" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="4,3"/>')
    # Handle (ribbon box arch)
    parts.append(f'<path d="M {mx+43} {my+24} C {mx+82} {my+18}, {mx+82} {my+92}, {mx+41} {my+92}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
    parts.append(f'<path d="M {mx+43} {my+24} C {mx+82} {my+18}, {mx+82} {my+92}, {mx+41} {my+92}" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>')
    # Handle guide box
    parts.append(f'<rect x="{mx+43}" y="{my+16}" width="35" height="82" fill="none" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3,3"/>')

    # Apple (Modified Sphere + Tapered Dimple)
    ax, ay = 666, 212
    parts.append(f'<circle cx="{ax}" cy="{ay}" r="40" fill="none" stroke="{BLUE}" stroke-width="1.2" stroke-dasharray="4,3"/>')
    # Organic apple contour slightly tapered at bottom
    parts.append(
        f'<path d="M {ax} {ay-32} '
        f'C {ax+25} {ay-46}, {ax+44} {ay-17}, {ax+38} {ay+12} '
        f'C {ax+32} {ay+36}, {ax+14} {ay+44}, {ax} {ay+38} '
        f'C {ax-14} {ay+44}, {ax-32} {ay+36}, {ax-38} {ay+12} '
        f'C {ax-44} {ay-17}, {ax-25} {ay-46}, {ax} {ay-32} Z" '
        f'fill="#fef2f2" fill-opacity="0.7" stroke="{INK}" stroke-width="2"/>'
    )
    # Cross contours wrapping the apple
    parts.append(f'<path d="M {ax-39} {ay+2} Q {ax} {ay+19} {ax+39} {ay+2}" fill="none" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="4,3"/>')
    parts.append(f'<path d="M {ax} {ay-32} Q {ax+15} {ay+4} {ax+2} {ay+38}" fill="none" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="4,3"/>')
    # Stem
    parts.append(f'<path d="M {ax} {ay-29} Q {ax+6} {ay-46} {ax+14} {ay-54}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>')

    # Callout labels
    parts.append(f'<text x="486" y="280" text-anchor="middle" class="lbl">Mug = Cylinder + Box Handle</text>')
    parts.append(f'<text x="486" y="295" text-anchor="middle" class="xs">Base ellipse curves rounder</text>')
    parts.append(f'<text x="666" y="280" text-anchor="middle" class="lbl">Apple = Tapered Sphere</text>')
    parts.append(f'<text x="666" y="295" text-anchor="middle" class="xs">Cross-contours show volume</text>')

    return svg_wrap(w, h, "\n  ".join(parts), defs)


def fig03_perspective_ellipses() -> str:
    """1-Point, 2-Point perspective + Cylinder ellipses flattening toward the horizon / eye level."""
    w, h = 760, 360
    parts: list[str] = []

    # Panel A: 1-Point Perspective & Boxes relative to Horizon
    parts.append(f'<rect x="14" y="14" width="234" height="332" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    parts.append('<text x="26" y="36" class="title">A. 1-Point Perspective</text>')
    hl_y = 176
    vp1_x, vp1_y = 131, hl_y
    # Horizon line
    parts.append(f'<line x1="22" y1="{hl_y}" x2="240" y2="{hl_y}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5,3"/>')
    parts.append(f'<text x="26" y="{hl_y - 5}" font-size="9.5" font-weight="700" fill="{RED}">EYE LEVEL / HORIZON</text>')
    parts.append(f'<circle cx="{vp1_x}" cy="{vp1_y}" r="4" fill="{RED}"/>')
    parts.append(f'<text x="{vp1_x + 7}" y="{vp1_y + 13}" font-size="10" font-weight="700" fill="{RED}">VP</text>')

    # Box ABOVE eye level (top-left) -> see bottom face
    bx, by, bw_, bh_ = 36, 70, 56, 42
    # Receding lines to VP
    parts.append(f'<line x1="{bx}" y1="{by+bh_}" x2="{vp1_x}" y2="{vp1_y}" stroke="{BLUE}" stroke-width="0.9" stroke-opacity="0.5"/>')
    parts.append(f'<line x1="{bx+bw_}" y1="{by+bh_}" x2="{vp1_x}" y2="{vp1_y}" stroke="{BLUE}" stroke-width="0.9" stroke-opacity="0.5"/>')
    parts.append(f'<line x1="{bx+bw_}" y1="{by}" x2="{vp1_x}" y2="{vp1_y}" stroke="{BLUE}" stroke-width="0.9" stroke-opacity="0.5"/>')
    # Interpolate back vertices at t=0.35
    def lerp(p1, p2, t):
        return (p1[0] + (p2[0] - p1[0]) * t, p1[1] + (p2[1] - p1[1]) * t)
    p_bl = lerp((bx, by+bh_), (vp1_x, vp1_y), 0.34)
    p_br = lerp((bx+bw_, by+bh_), (vp1_x, vp1_y), 0.34)
    p_tr = lerp((bx+bw_, by), (vp1_x, vp1_y), 0.34)
    parts.append(f'<polygon points="{bx},{by+bh_} {bx+bw_},{by+bh_} {p_br[0]:.1f},{p_br[1]:.1f} {p_bl[0]:.1f},{p_bl[1]:.1f}" fill="#cbd5e1" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'<polygon points="{bx+bw_},{by} {p_tr[0]:.1f},{p_tr[1]:.1f} {p_br[0]:.1f},{p_br[1]:.1f} {bx+bw_},{by+bh_}" fill="#94a3b8" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'<rect x="{bx}" y="{by}" width="{bw_}" height="{bh_}" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<text x="131" y="59" text-anchor="middle" class="xs">Above eye level (see underside)</text>')

    # Box BELOW eye level (bottom-right) -> see top face
    bx2, by2, bw2, bh2 = 152, 240, 62, 48
    parts.append(f'<line x1="{bx2}" y1="{by2}" x2="{vp1_x}" y2="{vp1_y}" stroke="{BLUE}" stroke-width="0.9" stroke-opacity="0.5"/>')
    parts.append(f'<line x1="{bx2+bw2}" y1="{by2}" x2="{vp1_x}" y2="{vp1_y}" stroke="{BLUE}" stroke-width="0.9" stroke-opacity="0.5"/>')
    parts.append(f'<line x1="{bx2}" y1="{by2+bh2}" x2="{vp1_x}" y2="{vp1_y}" stroke="{BLUE}" stroke-width="0.9" stroke-opacity="0.5"/>')
    q_tl = lerp((bx2, by2), (vp1_x, vp1_y), 0.34)
    q_tr = lerp((bx2+bw2, by2), (vp1_x, vp1_y), 0.34)
    q_bl = lerp((bx2, by2+bh2), (vp1_x, vp1_y), 0.34)
    parts.append(f'<polygon points="{bx2},{by2} {bx2+bw2},{by2} {q_tr[0]:.1f},{q_tr[1]:.1f} {q_tl[0]:.1f},{q_tl[1]:.1f}" fill="#e2e8f0" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'<polygon points="{bx2},{by2} {q_tl[0]:.1f},{q_tl[1]:.1f} {q_bl[0]:.1f},{q_bl[1]:.1f} {bx2},{by2+bh2}" fill="#94a3b8" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'<rect x="{bx2}" y="{by2}" width="{bw2}" height="{bh2}" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<text x="131" y="314" text-anchor="middle" class="xs">Below eye level (see top face)</text>')
    parts.append(f'<text x="131" y="330" text-anchor="middle" class="xs">Front faces stay flat &amp; parallel</text>')

    # Panel B: 2-Point Perspective
    parts.append(f'<rect x="260" y="14" width="268" height="332" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    parts.append('<text x="274" y="36" class="title">B. 2-Point Perspective (Corner View)</text>')
    vpl = (274, hl_y)
    vpr = (514, hl_y)
    parts.append(f'<line x1="268" y1="{hl_y}" x2="520" y2="{hl_y}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5,3"/>')
    parts.append(f'<circle cx="{vpl[0]}" cy="{vpl[1]}" r="4" fill="{RED}"/>')
    parts.append(f'<text x="{vpl[0]+2}" y="{vpl[1]-8}" font-size="9.5" font-weight="700" fill="{RED}">VP Left</text>')
    parts.append(f'<circle cx="{vpr[0]}" cy="{vpr[1]}" r="4" fill="{RED}"/>')
    parts.append(f'<text x="{vpr[0]-2}" y="{vpr[1]-8}" text-anchor="end" font-size="9.5" font-weight="700" fill="{RED}">VP Right</text>')

    # Front vertical corner of a 2-point box straddling the horizon (building)
    cx_b = 394
    top_c = (cx_b, 108)
    bot_c = (cx_b, 260)
    # Construction rays
    for p in (top_c, bot_c):
        parts.append(f'<line x1="{p[0]}" y1="{p[1]}" x2="{vpl[0]}" y2="{vpl[1]}" stroke="{BLUE}" stroke-width="0.9" stroke-opacity="0.45"/>')
        parts.append(f'<line x1="{p[0]}" y1="{p[1]}" x2="{vpr[0]}" y2="{vpr[1]}" stroke="{BLUE}" stroke-width="0.9" stroke-opacity="0.45"/>')
    tl = lerp(top_c, vpl, 0.48)
    bl = lerp(bot_c, vpl, 0.48)
    tr = lerp(top_c, vpr, 0.45)
    br = lerp(bot_c, vpr, 0.45)
    parts.append(f'<polygon points="{top_c[0]},{top_c[1]} {tl[0]:.1f},{tl[1]:.1f} {bl[0]:.1f},{bl[1]:.1f} {bot_c[0]},{bot_c[1]}" fill="#e2e8f0" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="{top_c[0]},{top_c[1]} {tr[0]:.1f},{tr[1]:.1f} {br[0]:.1f},{br[1]:.1f} {bot_c[0]},{bot_c[1]}" fill="#94a3b8" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<line x1="{cx_b}" y1="{top_c[1]}" x2="{cx_b}" y2="{bot_c[1]}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'<text x="{cx_b}" y="94" text-anchor="middle" class="sm">Nearest vertical corner</text>')
    parts.append(f'<text x="{cx_b}" y="302" text-anchor="middle" class="xs">Verticals stay strictly vertical.</text>')
    parts.append(f'<text x="{cx_b}" y="317" text-anchor="middle" class="xs">Left edges aim at VP Left; right edges at VP Right.</text>')
    parts.append(f'<text x="{cx_b}" y="332" text-anchor="middle" class="xs">Keep VPs wide apart to avoid fish-eye distortion.</text>')

    # Panel C: Ellipses in Perspective
    parts.append(f'<rect x="540" y="14" width="206" height="332" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    parts.append('<text x="554" y="36" class="title">C. Ellipses &amp; Eye Level</text>')
    ecx = 643
    parts.append(f'<line x1="548" y1="{hl_y}" x2="738" y2="{hl_y}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5,3"/>')
    parts.append(f'<line x1="{ecx}" y1="54" x2="{ecx}" y2="302" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="4,3"/>')

    # Cylinder vertical edges connecting ellipses
    parts.append(f'<line x1="{ecx-46}" y1="74" x2="{ecx-46}" y2="278" stroke="{INK}" stroke-width="1.3" stroke-opacity="0.45"/>')
    parts.append(f'<line x1="{ecx+46}" y1="74" x2="{ecx+46}" y2="278" stroke="{INK}" stroke-width="1.3" stroke-opacity="0.45"/>')

    ellipses = [
        (74, 22, "Wide (far above)"),
        (126, 11, "Narrower"),
        (hl_y, 0.8, "Flat line at eye level"),
        (226, 11, "Opens below"),
        (278, 22, "Widest (mug base)"),
    ]
    for ey, ry, lbl in ellipses:
        if ry < 2:
            parts.append(f'<line x1="{ecx-46}" y1="{ey}" x2="{ecx+46}" y2="{ey}" stroke="{INK}" stroke-width="2.4"/>')
        else:
            fill = "#e2e8f0" if ey > hl_y else "#cbd5e1"
            parts.append(f'<ellipse cx="{ecx}" cy="{ey}" rx="46" ry="{ry}" fill="{fill}" fill-opacity="0.7" stroke="{INK}" stroke-width="1.8"/>')
        ly = ey - ry - 5 if ey < hl_y else ey + ry + 13
        if ry < 2:
            ly = ey - 7
        parts.append(f'<text x="{ecx}" y="{ly}" text-anchor="middle" class="xs" font-weight="600">{lbl}</text>')

    parts.append(f'<text x="{ecx}" y="330" text-anchor="middle" class="xs">Minor axis aligns with cylinder axis</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig04_light_shadow_sphere() -> str:
    """Crisp shaded sphere demonstrating all 8 zones of light & shadow anatomy."""
    w, h = 760, 380
    defs = """
    <radialGradient id="litSphere" cx="34%" cy="32%" r="68%" fx="30%" fy="28%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="16%" stop-color="#f1f5f9"/>
      <stop offset="44%" stop-color="#cbd5e1"/>
      <stop offset="68%" stop-color="#64748b"/>
      <stop offset="82%" stop-color="#1e293b"/>
      <stop offset="93%" stop-color="#334155"/>
      <stop offset="100%" stop-color="#475569"/>
    </radialGradient>
    <radialGradient id="reflectedGlow" cx="76%" cy="78%" r="36%">
      <stop offset="0%" stop-color="#94a3b8" stop-opacity="0.52"/>
      <stop offset="55%" stop-color="#64748b" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#1e293b" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="castGrad" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#0f172a" stop-opacity="0.92"/>
      <stop offset="55%" stop-color="#334155" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#94a3b8" stop-opacity="0.18"/>
    </linearGradient>
    <linearGradient id="tableGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#e2e8f0"/>
      <stop offset="100%" stop-color="#f8fafc"/>
    </linearGradient>
    <clipPath id="sphereClip">
      <circle cx="345" cy="186" r="102"/>
    </clipPath>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f172a"/>
    </marker>
    <marker id="arrAmber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
    </marker>
    """
    parts: list[str] = []

    # Background & Tabletop
    parts.append('<rect x="16" y="16" width="728" height="304" rx="8" fill="#f1f5f9" stroke="#cbd5e1"/>')
    parts.append('<rect x="17" y="232" width="726" height="87" rx="0" fill="url(#tableGrad)"/>')
    parts.append('<line x1="17" y1="232" x2="743" y2="232" stroke="#cbd5e1" stroke-width="1.2"/>')

    # Light source indicator (top-left)
    parts.append(f'<circle cx="90" cy="64" r="14" fill="#fef3c7" stroke="{AMBER}" stroke-width="2"/>')
    parts.append(f'<line x1="108" y1="74" x2="188" y2="112" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#arrAmber)"/>')
    parts.append(f'<line x1="100" y1="84" x2="174" y2="122" stroke="{AMBER}" stroke-width="1.4" stroke-dasharray="4,3"/>')
    parts.append(f'<text x="90" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="{AMBER}">LIGHT SOURCE</text>')

    # Cast shadow on table (harder near sphere, softer further right)
    parts.append('<ellipse cx="458" cy="276" rx="134" ry="26" fill="url(#castGrad)"/>')
    # Ambient occlusion (darkest contact crevice right under sphere)
    parts.append('<ellipse cx="352" cy="285" rx="44" ry="8" fill="#020617"/>')

    # Main Sphere
    sx, sy, sr = 345, 186, 102
    parts.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="url(#litSphere)"/>')
    # Subtle terminator core band & bounce glow clipped inside sphere
    parts.append(f'<g clip-path="url(#sphereClip)">')
    parts.append(f'  <path d="M 412 88 C 396 154, 344 218, 250 250 C 266 276, 304 294, 352 292 C 424 288, 460 220, 444 120 Z" fill="#0f172a" fill-opacity="0.34"/>')
    parts.append(f'  <circle cx="{sx}" cy="{sy}" r="{sr}" fill="url(#reflectedGlow)"/>')
    parts.append('</g>')
    # Specular highlight dot
    parts.append('<ellipse cx="308" cy="144" rx="14" ry="10" transform="rotate(-24 308 144)" fill="#ffffff" fill-opacity="0.92"/>')
    # Crisp subtle rim outline
    parts.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="none" stroke="#475569" stroke-width="0.9" stroke-opacity="0.5"/>')

    # Callout helper
    def callout(lx, ly, tx, ty, title, sub, anchor="start"):
        parts.append(f'<line x1="{lx}" y1="{ly}" x2="{tx}" y2="{ty}" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr)"/>')
        dx = 6 if anchor == "start" else -6
        parts.append(f'<text x="{lx + dx}" y="{ly + 2}" text-anchor="{anchor}" class="lbl">{title}</text>')
        parts.append(f'<text x="{lx + dx}" y="{ly + 15}" text-anchor="{anchor}" class="xs">{sub}</text>')

    # Left-side callouts (Light family)
    callout(186, 140, 294, 144, "1. Highlight", "Mirror-like glare of light", "end")
    callout(186, 182, 272, 178, "2. Center Light", "True local color, facing light", "end")
    callout(186, 224, 286, 218, "3. Halftone", "Form turns away from light", "end")
    callout(194, 284, 326, 285, "7. Occlusion Shadow", "Darkest crevice (no light enters)", "end")

    # Right-side callouts (Shadow family)
    callout(524, 96, 388, 152, "4. Terminator", "Border where light stops hitting", "start")
    callout(524, 144, 396, 196, "5. Core Shadow", "Darkest band on the form itself", "start")
    callout(524, 194, 412, 232, "6. Reflected Light", "Table bounce (stays in shadow!)", "start")
    callout(524, 258, 502, 274, "8. Cast Shadow", "Sharp near base, softer far away", "start")

    # Bottom golden rule banner
    parts.append(f'<rect x="16" y="330" width="728" height="36" rx="6" fill="#eff6ff" stroke="{BLUE}" stroke-width="1.2"/>')
    parts.append(f'<text x="380" y="352" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">THE GOLDEN RULE: Keep Light (1–3) &amp; Shadow (4–8) separate — Reflected Light is NEVER brighter than the Halftone.</text>')

    return svg_wrap(w, h, "\n  ".join(parts), defs)


def fig05_notan_thumbnails() -> str:
    """Three 2-inch Notan/3-value thumbnail comparisons + Hard/Soft/Lost edge strip."""
    w, h = 760, 350
    defs = """
    <linearGradient id="softEdge" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1e293b"/>
      <stop offset="38%" stop-color="#1e293b"/>
      <stop offset="68%" stop-color="#e2e8f0"/>
      <stop offset="100%" stop-color="#e2e8f0"/>
    </linearGradient>
    <linearGradient id="lostEdge" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#334155"/>
      <stop offset="100%" stop-color="#334155"/>
    </linearGradient>
    """
    parts: list[str] = []

    parts.append('<text x="20" y="26" class="title">A. Three 2-Minute Value Thumbnails (Solve Composition Before Drawing Big)</text>')

    # Box 1: Weak / Dead Center
    x1, y1, bw, bh = 20, 38, 224, 152
    parts.append(f'<rect x="{x1}" y="{y1}" width="{bw}" height="{bh}" fill="#f8fafc" stroke="{RED}" stroke-width="2"/>')
    parts.append(f'<rect x="{x1}" y="{y1+106}" width="{bw}" height="46" fill="#cbd5e1"/>')
    # Centered symmetrical mug + fruit glued directly in center
    parts.append(f'<rect x="{x1+88}" y="{y1+48}" width="48" height="68" rx="4" fill="#1e293b"/>')
    parts.append(f'<circle cx="{x1+54}" cy="{y1+98}" r="18" fill="#475569"/>')
    parts.append(f'<circle cx="{x1+170}" cy="{y1+98}" r="18" fill="#475569"/>')
    parts.append(f'<text x="{x1+bw/2}" y="{y1+bh+17}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{RED}">1. Bullseye &amp; Symmetrical (Static)</text>')
    parts.append(f'<text x="{x1+bw/2}" y="{y1+bh+31}" text-anchor="middle" class="xs">Equal spacing, dead center, boring rhythm</text>')

    # Box 2: Awkward Tangents & Cramped
    x2 = 268
    parts.append(f'<rect x="{x2}" y="{y1}" width="{bw}" height="{bh}" fill="#f8fafc" stroke="{AMBER}" stroke-width="2"/>')
    parts.append(f'<rect x="{x2}" y="{y1+114}" width="{bw}" height="38" fill="#cbd5e1"/>')
    # Mug kissing top border, apple kissing right edge of mug and bottom edge
    parts.append(f'<rect x="{x2+62}" y="{y1+2}" width="64" height="114" rx="3" fill="#1e293b"/>')
    parts.append(f'<circle cx="{x2+148}" cy="{y1+130}" r="22" fill="#334155"/>')
    # Tangent warning circles
    parts.append(f'<circle cx="{x2+94}" cy="{y1+2}" r="9" fill="none" stroke="{RED}" stroke-width="1.6"/>')
    parts.append(f'<circle cx="{x2+126}" cy="{y1+116}" r="9" fill="none" stroke="{RED}" stroke-width="1.6"/>')
    parts.append(f'<text x="{x2+bw/2}" y="{y1+bh+17}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{AMBER}">2. Tangents &amp; Cramped Edges</text>')
    parts.append(f'<text x="{x2+bw/2}" y="{y1+bh+31}" text-anchor="middle" class="xs">Objects barely kiss edges (red circles)</text>')

    # Box 3: Strong Asymmetric Notan
    x3 = 516
    parts.append(f'<rect x="{x3}" y="{y1}" width="{bw}" height="{bh}" fill="#f8fafc" stroke="{GREEN}" stroke-width="2"/>')
    # Rule of thirds faint grid
    parts.append(f'<line x1="{x3+bw/3:.1f}" y1="{y1}" x2="{x3+bw/3:.1f}" y2="{y1+bh}" stroke="{BLUE}" stroke-opacity="0.22" stroke-dasharray="3,3"/>')
    parts.append(f'<line x1="{x3+2*bw/3:.1f}" y1="{y1}" x2="{x3+2*bw/3:.1f}" y2="{y1+bh}" stroke="{BLUE}" stroke-opacity="0.22" stroke-dasharray="3,3"/>')
    # Dark dramatic backdrop shadow on left + table midtone
    parts.append(f'<polygon points="{x3},{y1} {x3+96},{y1} {x3+66},{y1+108} {x3},{y1+108}" fill="#1e293b"/>')
    parts.append(f'<rect x="{x3}" y="{y1+108}" width="{bw}" height="44" fill="#cbd5e1"/>')
    # Cast shadow linking shapes
    parts.append(f'<polygon points="{x3+66},{y1+118} {x3+198},{y1+124} {x3+182},{y1+138} {x3+56},{y1+132}" fill="#1e293b"/>')
    # Lit mug off-center left overlapping dark backdrop (high contrast focal point!)
    parts.append(f'<rect x="{x3+58}" y="{y1+42}" width="54" height="78" rx="4" fill="#ffffff" stroke="#1e293b" stroke-width="1.6"/>')
    parts.append(f'<rect x="{x3+88}" y="{y1+43}" width="23" height="76" rx="2" fill="#334155"/>')
    # Overlapping apple in front right
    parts.append(f'<circle cx="{x3+126}" cy="{y1+108}" r="22" fill="#e2e8f0" stroke="#1e293b" stroke-width="1.6"/>')
    parts.append(f'<path d="M {x3+126} {y1+86} A 22 22 0 0 1 {x3+126} {y1+130} C {x3+134} {y1+118} {x3+134} {y1+98} {x3+126} {y1+86} Z" fill="#1e293b"/>')
    parts.append(f'<text x="{x3+bw/2}" y="{y1+bh+17}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{GREEN}">3. Strong Asymmetric Notan (Winner)</text>')
    parts.append(f'<text x="{x3+bw/2}" y="{y1+bh+31}" text-anchor="middle" class="xs">Clear overlap, off-center focal contrast, linked shadows</text>')

    # Bottom Panel: Edge Hierarchy
    parts.append('<text x="20" y="250" class="title">B. Edge Control: How Sharpness Directs the Viewer\'s Eye</text>')
    ey = 262
    eh = 46
    # Hard edge
    parts.append(f'<rect x="20" y="{ey}" width="112" height="{eh}" fill="#1e293b"/>')
    parts.append(f'<rect x="132" y="{ey}" width="112" height="{eh}" fill="#e2e8f0"/>')
    parts.append(f'<rect x="20" y="{ey}" width="224" height="{eh}" fill="none" stroke="{BORDER}"/>')
    parts.append(f'<text x="132" y="{ey+eh+16}" text-anchor="middle" class="lbl">Hard Edge (Focal Point)</text>')
    parts.append(f'<text x="132" y="{ey+eh+30}" text-anchor="middle" class="xs">Grabs attention; crisp shadows &amp; contours</text>')

    # Soft edge
    parts.append(f'<rect x="268" y="{ey}" width="224" height="{eh}" fill="url(#softEdge)" stroke="{BORDER}"/>')
    parts.append(f'<text x="380" y="{ey+eh+16}" text-anchor="middle" class="lbl">Soft Edge (Turning Form)</text>')
    parts.append(f'<text x="380" y="{ey+eh+30}" text-anchor="middle" class="xs">Rounded surfaces, distant cast shadows</text>')

    # Lost edge
    parts.append(f'<rect x="516" y="{ey}" width="224" height="{eh}" fill="url(#lostEdge)" stroke="{BORDER}"/>')
    parts.append(f'<line x1="628" y1="{ey+8}" x2="628" y2="{ey+eh-8}" stroke="#64748b" stroke-width="1" stroke-dasharray="3,4"/>')
    parts.append(f'<text x="628" y="{ey+eh+16}" text-anchor="middle" class="lbl">Lost Edge (Merged Shadow)</text>')
    parts.append(f'<text x="628" y="{ey+eh+30}" text-anchor="middle" class="xs">Shadow side merges into dark background</text>')

    return svg_wrap(w, h, "\n  ".join(parts), defs)


def fig06_hue_value_chroma() -> str:
    """Visual 3-axis breakdown of Color: Hue, Value, and Chroma (Saturation)."""
    w, h = 760, 290
    parts: list[str] = []

    # Panel 1: Hue
    parts.append(f'<rect x="16" y="16" width="230" height="258" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    parts.append('<text x="131" y="40" text-anchor="middle" class="title">1. HUE ("Which Color?")</text>')
    parts.append('<text x="131" y="56" text-anchor="middle" class="xs">Position around the color wheel</text>')
    hues = [
        ("#ef4444", "Red"),
        ("#f97316", "Orange"),
        ("#eab308", "Yellow"),
        ("#22c55e", "Green"),
        ("#06b6d4", "Cyan"),
        ("#2563eb", "Blue"),
        ("#8b5cf6", "Violet"),
        ("#ec4899", "Magenta"),
    ]
    cx, cy, R = 131, 162, 52
    for i, (col, name) in enumerate(hues):
        ang = math.radians(i * 45 - 90)
        x = cx + R * math.cos(ang)
        y = cy + R * math.sin(ang)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="{col}" stroke="#ffffff" stroke-width="2"/>')
        lx = cx + (R + 28) * math.cos(ang)
        ly = cy + (R + 24) * math.sin(ang) + 3
        if i == 0:
            ly = cy - R - 20
        elif i == 4:
            ly = cy + R + 27
        elif i == 2:
            lx = cx + R + 32
        elif i == 6:
            lx = cx - R - 30
        parts.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" class="xs" font-weight="600">{name}</text>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="19" fill="#ffffff" stroke="{BORDER}"/>')
    parts.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" class="sm" font-weight="700">HUE</text>')

    # Panel 2: Value
    parts.append(f'<rect x="264" y="16" width="232" height="258" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    parts.append('<text x="380" y="40" text-anchor="middle" class="title">2. VALUE ("How Light/Dark?")</text>')
    parts.append('<text x="380" y="56" text-anchor="middle" class="xs">Same hue (Blue), changing lightness only</text>')
    blue_vals = [
        ("#eff6ff", "Tint (+White)", INK),
        ("#bfdbfe", "High Light", INK),
        ("#60a5fa", "Light", INK),
        ("#2563eb", "Pure Blue", "#ffffff"),
        ("#1d4ed8", "Mid Dark", "#ffffff"),
        ("#1e3a8a", "Deep Shade", "#ffffff"),
        ("#0f172a", "Near Black", "#ffffff"),
    ]
    vx, vy, vw, vh = 292, 68, 176, 26
    for i, (col, lbl, tcol) in enumerate(blue_vals):
        y = vy + i * vh
        parts.append(f'<rect x="{vx}" y="{y}" width="{vw}" height="{vh}" fill="{col}" stroke="#ffffff" stroke-width="1"/>')
        parts.append(f'<text x="{vx+vw/2}" y="{y+17}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{tcol}">{lbl}</text>')
    parts.append(f'<text x="380" y="264" text-anchor="middle" class="xs" font-weight="600">Value builds 3D form &amp; readability</text>')

    # Panel 3: Chroma
    parts.append(f'<rect x="514" y="16" width="230" height="258" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    parts.append('<text x="629" y="40" text-anchor="middle" class="title">3. CHROMA ("How Intense?")</text>')
    parts.append('<text x="629" y="56" text-anchor="middle" class="xs">Same hue &amp; value, pure &#8594; neutral gray</text>')

    # Horizontal chroma ramp for Red at mid-value
    red_chroma = ["#dc2626", "#c44242", "#ab5959", "#946c6c", "#807b7b"]
    rc_lbl = ["100%", "75%", "50%", "25%", "0%"]
    rx0, ry0, rw, rh = 532, 82, 39, 54
    for i, (col, lbl) in enumerate(zip(red_chroma, rc_lbl)):
        x = rx0 + i * rw
        parts.append(f'<rect x="{x}" y="{ry0}" width="{rw}" height="{rh}" fill="{col}" stroke="#ffffff" stroke-width="1"/>')
        parts.append(f'<text x="{x+rw/2}" y="{ry0+rh+14}" text-anchor="middle" class="xs">{lbl}</text>')
    parts.append('<text x="629" y="76" text-anchor="middle" class="sm">Red &#8594; Neutral Gray (add complement)</text>')

    # Horizontal chroma ramp for Green at mid-value
    grn_chroma = ["#16a34a", "#37995c", "#548f6c", "#6c8678", "#7b807d"]
    gy0 = 176
    for i, (col, lbl) in enumerate(zip(grn_chroma, rc_lbl)):
        x = rx0 + i * rw
        parts.append(f'<rect x="{x}" y="{gy0}" width="{rw}" height="{rh}" fill="{col}" stroke="#ffffff" stroke-width="1"/>')
        parts.append(f'<text x="{x+rw/2}" y="{gy0+rh+14}" text-anchor="middle" class="xs">{lbl}</text>')
    parts.append('<text x="629" y="170" text-anchor="middle" class="sm">Green &#8594; Neutral Gray (add complement)</text>')
    parts.append('<text x="629" y="264" text-anchor="middle" class="xs" font-weight="600">Save high chroma for your focal point!</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig07_split_primary_wheel() -> str:
    """Split-Primary Color Wheel showing warm/cool biases and clean vs. muddy secondary mixes."""
    w, h = 760, 380
    parts: list[str] = []

    # Left side: Split-Primary Wheel
    cx, cy, R = 212, 224, 90
    parts.append('<text x="20" y="28" class="title">A. The 6-Color Split-Primary Wheel</text>')
    parts.append('<text x="20" y="45" class="sm">Mix two pigments that lean toward each other for clean, vivid secondaries.</text>')

    # Dashed outer ring
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{BORDER}" stroke-width="1.5" stroke-dasharray="4,4"/>')

    # 6 Split Primaries positioned in pairs around the circle
    # Angles in degrees (0 = right, -90 = top)
    primaries = [
        (-112, "#fef08a", "Cool Yellow", "(Lemon / Hansa)", INK),
        (-68, "#facc15", "Warm Yellow", "(Cad. Yellow)", INK),
        (8, "#ef4444", "Warm Red", "(Cad. Red Lt)", "#ffffff"),
        (52, "#be123c", "Cool Red", "(Quin. Rose)", "#ffffff"),
        (128, "#1d4ed8", "Warm Blue", "(Ultramarine)", "#ffffff"),
        (172, "#0284c7", "Cool Blue", "(Phthalo/Cerul.)", "#ffffff"),
    ]

    # Clean secondary arc bridges + resulting clean swatch
    secondaries = [
        (-30, "#f97316", "Clean Orange", "Warm Y + Warm R"),
        (90, "#7c3aed", "Clean Violet", "Cool R + Warm B"),
        (210, "#16a34a", "Clean Green", "Cool B + Cool Y"),
    ]

    def pt(deg, rad):
        a = math.radians(deg)
        return (cx + rad * math.cos(a), cy + rad * math.sin(a))

    # Draw clean mixing arcs between adjacent split primaries
    clean_pairs = [(-68, 8, "#f97316"), (52, 128, "#7c3aed"), (172, -112, "#16a34a")]
    for a1, a2, col in clean_pairs:
        p1 = pt(a1, R)
        p2 = pt(a2, R)
        parts.append(f'<path d="M {p1[0]:.1f} {p1[1]:.1f} A {R} {R} 0 0 1 {p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{col}" stroke-width="5" stroke-opacity="0.45"/>')

    # Draw muddy center circle
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="33" fill="#6b635b" stroke="{BORDER}" stroke-width="1.5"/>')
    parts.append(f'<text x="{cx}" y="{cy-5}" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">NEUTRALS</text>')
    parts.append(f'<text x="{cx}" y="{cy+8}" text-anchor="middle" font-size="9" fill="#e2e8f0">Cross-bias</text>')
    parts.append(f'<text x="{cx}" y="{cy+19}" text-anchor="middle" font-size="9" fill="#e2e8f0">mixes = mud</text>')

    # Draw Secondary badges on outer side
    for deg, col, name, recipe in secondaries:
        p = pt(deg, R)
        parts.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="19" fill="{col}" stroke="#ffffff" stroke-width="2.5"/>')
        parts.append(f'<text x="{p[0]:.1f}" y="{p[1]+3:.1f}" text-anchor="middle" font-size="9" font-weight="700" fill="#ffffff">{name.split()[1]}</text>')

    # Draw Primary circles & labels cleanly positioned inside 0..426
    label_pos = {
        -112: (cx - 46, cy - R - 26, "end"),
        -68: (cx + 46, cy - R - 26, "start"),
        8: (cx + R + 24, cy + 12, "start"),
        52: (cx + 68, cy + R + 16, "start"),
        128: (cx - 68, cy + R + 16, "end"),
        172: (cx - R - 24, cy + 12, "end"),
    }
    for deg, col, name, pig, tcol in primaries:
        p = pt(deg, R)
        parts.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="18" fill="{col}" stroke="{INK}" stroke-width="1.5"/>')
        lx, ly, anchor = label_pos[deg]
        parts.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" class="lbl">{name}</text>')
        parts.append(f'<text x="{lx:.1f}" y="{ly+12:.1f}" text-anchor="{anchor}" class="xs">{pig}</text>')

    # Right side: Clean vs Muddy Comparison Table
    rx = 436
    parts.append(f'<rect x="{rx}" y="58" width="308" height="296" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    parts.append(f'<text x="{rx+16}" y="82" class="title">B. Why Pigment Bias Matters</text>')
    parts.append(f'<text x="{rx+16}" y="99" class="xs">Every real paint leans slightly toward a neighbor.</text>')

    rows = [
        ("Clean Green", "#fef08a", "#0284c7", "#16a34a", "Cool Yellow + Cool Blue", True),
        ("Olive / Muddy", "#facc15", "#1d4ed8", "#656d3c", "Warm Yellow + Warm Blue", False),
        ("Clean Violet", "#be123c", "#1d4ed8", "#7c3aed", "Cool Red + Warm Blue", True),
        ("Brownish Mud", "#ef4444", "#0284c7", "#6b544c", "Warm Red + Cool Blue", False),
        ("Clean Orange", "#facc15", "#ef4444", "#f97316", "Warm Yellow + Warm Red", True),
        ("Muted Coral", "#fef08a", "#be123c", "#b86b5e", "Cool Yellow + Cool Red", False),
    ]
    ry = 114
    for i, (title, c1, c2, cres, desc, is_clean) in enumerate(rows):
        y = ry + i * 38
        parts.append(f'<circle cx="{rx+24}" cy="{y+12}" r="10" fill="{c1}" stroke="{INK}" stroke-width="1"/>')
        parts.append(f'<text x="{rx+40}" y="{y+16}" text-anchor="middle" font-size="12" font-weight="700">+</text>')
        parts.append(f'<circle cx="{rx+56}" cy="{y+12}" r="10" fill="{c2}" stroke="{INK}" stroke-width="1"/>')
        parts.append(f'<text x="{rx+73}" y="{y+16}" text-anchor="middle" font-size="12" font-weight="700">=</text>')
        parts.append(f'<rect x="{rx+84}" y="{y+2}" width="32" height="20" rx="4" fill="{cres}" stroke="{INK}" stroke-width="1"/>')
        tag_col = GREEN if is_clean else SLATE
        parts.append(f'<text x="{rx+126}" y="{y+11}" font-size="11" font-weight="700" fill="{tag_col}">{title}</text>')
        parts.append(f'<text x="{rx+126}" y="{y+23}" class="xs">{desc}</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig08_brush_shapes() -> str:
    """Visual guide to the 6 workhorse brush shapes and the strokes they make."""
    w, h = 760, 320
    parts: list[str] = []
    parts.append('<text x="20" y="26" class="title">The Six Workhorse Brush Shapes &amp; Their Signature Marks</text>')

    brushes = [
        ("Round", "Detailing, washes, varied line", "round"),
        ("Flat", "Crisp edges, blocking in planes", "flat"),
        ("Bright", "Short, stiff; bold impasto marks", "bright"),
        ("Filbert", "Soft curved edges; portraits/petals", "filbert"),
        ("Fan", "Blending softly, grass &amp; foliage", "fan"),
        ("Liner / Rigger", "Long thin branches, rigging, scripts", "liner"),
    ]

    cw, ch = 114, 260
    x0, y0, gap = 20, 42, 7
    for i, (name, use, kind) in enumerate(brushes):
        x = x0 + i * (cw + gap)
        cx = x + cw / 2
        parts.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}"/>')

        # Handle & metal ferrule
        parts.append(f'<rect x="{cx-5}" y="{y0+96}" width="10" height="58" rx="3" fill="#92400e"/>')
        parts.append(f'<rect x="{cx-7}" y="{y0+68}" width="14" height="30" rx="1" fill="#cbd5e1" stroke="#64748b" stroke-width="1"/>')

        # Bristle head silhouette
        by = y0 + 68
        if kind == "round":
            parts.append(f'<path d="M {cx-7} {by} C {cx-11} {by-22}, {cx-4} {by-42}, {cx} {by-52} C {cx+4} {by-42}, {cx+11} {by-22}, {cx+7} {by} Z" fill="#1e293b"/>')
            # Mark profile: tapered stroke
            parts.append(f'<path d="M {x+16} {y0+186} C {x+36} {y0+176}, {x+64} {y0+174}, {x+98} {y0+188} C {x+64} {y0+196}, {x+34} {y0+194}, {x+16} {y0+186} Z" fill="{BLUE}"/>')
        elif kind == "flat":
            parts.append(f'<rect x="{cx-10}" y="{by-44}" width="20" height="44" rx="1" fill="#1e293b"/>')
            parts.append(f'<rect x="{x+18}" y="{y0+175}" width="78" height="22" fill="{BLUE}"/>')
        elif kind == "bright":
            parts.append(f'<rect x="{cx-10}" y="{by-26}" width="20" height="26" rx="1" fill="#1e293b"/>')
            parts.append(f'<rect x="{x+24}" y="{y0+176}" width="32" height="20" fill="{BLUE}"/>')
            parts.append(f'<rect x="{x+62}" y="{y0+176}" width="30" height="20" fill="{BLUE}" fill-opacity="0.7"/>')
        elif kind == "filbert":
            parts.append(f'<path d="M {cx-9} {by} L {cx-9} {by-26} A 9 18 0 0 1 {cx+9} {by-26} L {cx+9} {by} Z" fill="#1e293b"/>')
            parts.append(f'<rect x="{x+18}" y="{y0+176}" width="78" height="20" rx="10" fill="{BLUE}"/>')
        elif kind == "fan":
            parts.append(f'<path d="M {cx-6} {by} L {cx-28} {by-36} Q {cx} {by-50} {cx+28} {by-36} L {cx+6} {by} Z" fill="#1e293b"/>')
            for k in range(-3, 4):
                yy = y0 + 186 + k * 3.5
                parts.append(f'<path d="M {x+18} {yy:.1f} Q {cx} {yy-4:.1f} {x+96} {yy:.1f}" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
        elif kind == "liner":
            parts.append(f'<path d="M {cx-3} {by} L {cx-1.5} {by-50} L {cx} {by-56} L {cx+1.5} {by-50} L {cx+3} {by} Z" fill="#1e293b"/>')
            parts.append(f'<path d="M {x+16} {y0+192} C {x+36} {y0+172}, {x+68} {y0+200}, {x+98} {y0+176}" fill="none" stroke="{BLUE}" stroke-width="2.2" stroke-linecap="round"/>')

        # Labels
        parts.append(f'<text x="{cx}" y="{y0+168}" text-anchor="middle" class="xs" font-weight="600">Mark Profile</text>')
        parts.append(f'<text x="{cx}" y="{y0+220}" text-anchor="middle" class="lbl">{name}</text>')
        # Wrap short description into 2 lines cleanly
        words = use.split(" ")
        mid = len(words) // 2 + 1
        line1 = " ".join(words[:mid])
        line2 = " ".join(words[mid:])
        parts.append(f'<text x="{cx}" y="{y0+236}" text-anchor="middle" class="xs">{line1}</text>')
        parts.append(f'<text x="{cx}" y="{y0+249}" text-anchor="middle" class="xs">{line2}</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig09_head_proportions() -> str:
    """Friendly introductory head-proportion landmarks (Loomis-style thirds & halfway eye line)."""
    w, h = 760, 320
    parts: list[str] = []

    parts.append('<text x="20" y="26" class="title">Introductory Head Landmarks (Why Eyes Sit Halfway Down the Head)</text>')

    # Front view (left)
    fx, fy = 200, 174
    rx, ry = 76, 104
    # Cranium circle (Loomis ball)
    parts.append(f'<circle cx="{fx}" cy="{fy-24}" r="74" fill="#f8fafc" stroke="{BLUE}" stroke-width="1.3" stroke-dasharray="4,3"/>')
    # Head oval + jaw contour
    parts.append(
        f'<path d="M {fx-74} {fy-24} '
        f'C {fx-74} {fy-88}, {fx+74} {fy-88}, {fx+74} {fy-24} '
        f'L {fx+68} {fy+30} '
        f'C {fx+62} {fy+68}, {fx+28} {fy+102}, {fx} {fy+104} '
        f'C {fx-28} {fy+102}, {fx-62} {fy+68}, {fx-68} {fy+30} Z" '
        f'fill="#ffffff" fill-opacity="0.7" stroke="{INK}" stroke-width="2"/>'
    )
    # Ears (brow to nose base)
    parts.append(f'<path d="M {fx-73} {fy-12} C {fx-86} {fy-10}, {fx-86} {fy+32}, {fx-69} {fy+38}" fill="#f8fafc" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(f'<path d="M {fx+73} {fy-12} C {fx+86} {fy-10}, {fx+86} {fy+32}, {fx+69} {fy+38}" fill="#f8fafc" stroke="{INK}" stroke-width="1.5"/>')

    # Vertical centerline
    parts.append(f'<line x1="{fx}" y1="{fy-108}" x2="{fx}" y2="{fy+112}" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3,3"/>')

    # Landmark horizontal guide lines
    y_top = fy - 98
    y_hair = fy - 62
    y_brow = fy - 12
    y_eye = fy + 3   # Midpoint between y_top (76) and y_chin (278) is 177 == fy+3!
    y_nose = fy + 44
    y_mouth = fy + 68
    y_chin = fy + 104

    guides = [
        (y_top, "Top of Skull", MUTED),
        (y_hair, "Hairline (1/3)", SLATE),
        (y_brow, "Brow Line (1/3)", SLATE),
        (y_eye, "EYE LINE (1/2 of head!)", RED),
        (y_nose, "Base of Nose (1/3)", SLATE),
        (y_mouth, "Mouth Line", MUTED),
        (y_chin, "Chin", SLATE),
    ]
    for gy, lbl, col in guides:
        sw = "1.8" if col == RED else "1"
        dash = "" if col == RED else ' stroke-dasharray="4,3"'
        parts.append(f'<line x1="{fx-96}" y1="{gy}" x2="{fx+186}" y2="{gy}" stroke="{col}" stroke-width="{sw}"{dash}/>')
        fw = "700" if col == RED else "600"
        parts.append(f'<text x="{fx+194}" y="{gy+4}" font-size="10.5" font-weight="{fw}" fill="{col}">{lbl}</text>')

    # Simple eyes, brows, nose, mouth indications
    parts.append(f'<ellipse cx="{fx-30}" cy="{y_eye}" rx="13" ry="6" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(f'<circle cx="{fx-30}" cy="{y_eye}" r="4" fill="{INK}"/>')
    parts.append(f'<ellipse cx="{fx+30}" cy="{y_eye}" rx="13" ry="6" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(f'<circle cx="{fx+30}" cy="{y_eye}" r="4" fill="{INK}"/>')
    # Brows
    parts.append(f'<path d="M {fx-45} {y_brow+2} Q {fx-30} {y_brow-5} {fx-14} {y_brow+1}" fill="none" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'<path d="M {fx+14} {y_brow+1} Q {fx+30} {y_brow-5} {fx+45} {y_brow+2}" fill="none" stroke="{INK}" stroke-width="2"/>')
    # Nose wedge
    parts.append(f'<path d="M {fx-10} {y_nose-2} Q {fx} {y_nose+4} {fx+10} {y_nose-2}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    # Mouth
    parts.append(f'<path d="M {fx-22} {y_mouth} Q {fx} {y_mouth+3} {fx+22} {y_mouth}" fill="none" stroke="{INK}" stroke-width="1.8"/>')

    # Side-box callout explaining the 3 big takeaways
    bx = 566
    parts.append(f'<rect x="{bx}" y="54" width="176" height="236" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}"/>')
    parts.append(f'<text x="{bx+12}" y="78" class="lbl" fill="{BLUE}">Three Beginner Fixes</text>')
    tips = [
        ("1. Eyes sit at 1/2", "Most beginners put eyes", "way too high, shrinking", "the forehead &amp; skull."),
        ("2. Rule of Thirds", "Hairline &#8594; Brow &#8594; Nose", "&#8594; Chin divide the face", "into three equal bands."),
        ("3. Ears match middle", "Top of ear aligns near", "the brow; bottom aligns", "near base of nose."),
    ]
    ty = 100
    for head, l1, l2, l3 in tips:
        parts.append(f'<text x="{bx+12}" y="{ty}" font-size="10.5" font-weight="700" fill="{INK}">{head}</text>')
        parts.append(f'<text x="{bx+12}" y="{ty+14}" class="xs">{l1}</text>')
        parts.append(f'<text x="{bx+12}" y="{ty+26}" class="xs">{l2}</text>')
        parts.append(f'<text x="{bx+12}" y="{ty+38}" class="xs">{l3}</text>')
        ty += 62

    # 1/2 bracket on far left
    parts.append(f'<path d="M 88 {y_top} L 76 {y_top} L 76 {y_eye-2} L 88 {y_eye-2}" fill="none" stroke="{RED}" stroke-width="1.5"/>')
    parts.append(f'<text x="70" y="{(y_top+y_eye)/2+4}" text-anchor="end" font-size="10" font-weight="700" fill="{RED}">1/2</text>')
    parts.append(f'<path d="M 88 {y_eye+2} L 76 {y_eye+2} L 76 {y_chin} L 88 {y_chin}" fill="none" stroke="{RED}" stroke-width="1.5"/>')
    parts.append(f'<text x="70" y="{(y_eye+y_chin)/2+4}" text-anchor="end" font-size="10" font-weight="700" fill="{RED}">1/2</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig10_still_life_stages() -> str:
    """Three-stage progression of the Part 5 Still Life project: Block-In -> Value Study -> Color Finish."""
    w, h = 760, 315
    defs = """
    <linearGradient id="mugColor" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fffbeb"/>
      <stop offset="35%" stop-color="#fef3c7"/>
      <stop offset="68%" stop-color="#94a3b8"/>
      <stop offset="100%" stop-color="#475569"/>
    </linearGradient>
    <radialGradient id="appleColor" cx="35%" cy="32%" r="68%">
      <stop offset="0%" stop-color="#fef08a"/>
      <stop offset="28%" stop-color="#ef4444"/>
      <stop offset="72%" stop-color="#991b1b"/>
      <stop offset="100%" stop-color="#450a0a"/>
    </radialGradient>
    <linearGradient id="bgWarm" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e2e8f0"/>
      <stop offset="100%" stop-color="#94a3b8"/>
    </linearGradient>
    """
    parts: list[str] = []
    parts.append('<text x="20" y="26" class="title">Running Project Roadmap: From Blank Page to Finished Still Life in Three Stages</text>')

    pw, ph, py = 224, 198, 42
    xs = [20, 268, 516]

    # ---- STAGE 1: Envelope & Proportional Block-In ----
    x1 = xs[0]
    parts.append(f'<rect x="{x1}" y="{py}" width="{pw}" height="{ph}" rx="6" fill="#ffffff" stroke="{BORDER}" stroke-width="1.5"/>')
    # Outer envelope polygon (blue dashed)
    parts.append(f'<polygon points="{x1+44},{py+36} {x1+144},{py+36} {x1+194},{py+132} {x1+184},{py+174} {x1+36},{py+164}" fill="none" stroke="{BLUE}" stroke-width="1.2" stroke-dasharray="4,3"/>')
    # Tabletop line + cloth fold guide
    parts.append(f'<line x1="{x1+8}" y1="{py+144}" x2="{x1+pw-8}" y2="{py+144}" stroke="{BORDER}" stroke-width="1.1"/>')
    parts.append(f'<path d="M {x1+12} {py+178} Q {x1+74} {py+156}, {x1+140} {py+168} T {x1+214} {py+152}" fill="none" stroke="{SLATE}" stroke-width="1.2" stroke-dasharray="4,3"/>')
    # Mug centerline + cylinder construction
    mx1, my1 = x1 + 88, py + 54
    parts.append(f'<line x1="{mx1}" y1="{my1-16}" x2="{mx1}" y2="{my1+112}" stroke="{RED}" stroke-width="1" stroke-dasharray="3,3"/>')
    parts.append(f'<path d="M {mx1-34} {my1} L {mx1-31} {my1+96} A 31 10 0 0 0 {mx1+31} {my1+96} L {mx1+34} {my1}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<ellipse cx="{mx1}" cy="{my1}" rx="34" ry="11" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<ellipse cx="{mx1}" cy="{my1+96}" rx="31" ry="10" fill="none" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3,3"/>')
    # Handle block-in
    parts.append(f'<path d="M {mx1-34} {my1+18} C {mx1-60} {my1+18}, {mx1-60} {my1+72}, {mx1-32} {my1+72}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    # Apple sphere construction overlapping right front of mug
    ax1, ay1 = x1 + 148, py + 138
    parts.append(f'<circle cx="{ax1}" cy="{ay1}" r="28" fill="#ffffff" fill-opacity="0.88" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<path d="M {ax1} {ay1-24} Q {ax1+4} {ay1-38} {ax1+10} {ay1-42}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    # Plumb line check between mug right edge & apple left edge
    parts.append(f'<line x1="{mx1+34}" y1="{py+40}" x2="{mx1+34}" y2="{py+174}" stroke="{BLUE}" stroke-width="0.9" stroke-dasharray="2,3"/>')
    parts.append(f'<text x="{x1+pw/2}" y="{py+ph+18}" text-anchor="middle" class="lbl">Stage 1: Block-In &amp; Structure</text>')
    parts.append(f'<text x="{x1+pw/2}" y="{py+ph+33}" text-anchor="middle" class="xs">Envelope, centerlines, ellipses &amp; overlap</text>')
    parts.append(f'<text x="{x1+pw/2}" y="{py+ph+46}" text-anchor="middle" class="xs">(Light 2H/HB lines — zero shading yet)</text>')

    # Arrow 1 -> 2
    parts.append(f'<text x="256" y="{py+ph/2+5}" text-anchor="middle" font-size="18" font-weight="700" fill="{BLUE}">&#8594;</text>')

    # ---- STAGE 2: 3-Value Monochrome Study ----
    x2 = xs[1]
    parts.append(f'<rect x="{x2}" y="{py}" width="{pw}" height="{ph}" rx="6" fill="#cbd5e1" stroke="{BORDER}" stroke-width="1.5"/>')
    # Dark backdrop corner left for contrast + midtone table
    parts.append(f'<polygon points="{x2},{py} {x2+110},{py} {x2+84},{py+144} {x2},{py+144}" fill="#334155"/>')
    parts.append(f'<rect x="{x2}" y="{py+144}" width="{pw}" height="{ph-144}" fill="#e2e8f0"/>')
    # Folded cloth shadow wedge
    parts.append(f'<polygon points="{x2+6},{py+184} {x2+82},{py+156} {x2+156},{py+168} {x2+218},{py+148} {x2+218},{py+198} {x2+6},{py+198}" fill="#94a3b8"/>')
    # Unified dark cast shadow linking mug + apple
    parts.append(f'<ellipse cx="{x2+136}" cy="{py+160}" rx="74" ry="14" fill="#1e293b"/>')
    # Mug in 2 clean values (light side white, shadow side dark slate)
    mx2, my2 = x2 + 88, py + 54
    parts.append(f'<path d="M {mx2-34} {my2+18} C {mx2-56} {my2+18}, {mx2-56} {my2+72}, {mx2-32} {my2+72}" fill="none" stroke="#f8fafc" stroke-width="6" stroke-linecap="round"/>')
    parts.append(f'<path d="M {mx2-34} {my2} L {mx2-31} {my2+96} A 31 10 0 0 0 {mx2+31} {my2+96} L {mx2+34} {my2} Z" fill="#f8fafc"/>')
    parts.append(f'<path d="M {mx2+4} {my2} L {mx2+4} {my2+105} A 31 10 0 0 0 {mx2+31} {my2+96} L {mx2+34} {my2} Z" fill="#334155"/>')
    parts.append(f'<ellipse cx="{mx2}" cy="{my2}" rx="34" ry="11" fill="#e2e8f0" stroke="#475569" stroke-width="1"/>')
    parts.append(f'<ellipse cx="{mx2}" cy="{my2}" rx="28" ry="8" fill="#1e293b"/>')
    # Apple in clean light & shadow masses
    ax2, ay2 = x2 + 148, py + 138
    parts.append(f'<circle cx="{ax2}" cy="{ay2}" r="28" fill="#94a3b8"/>')
    parts.append(f'<path d="M {ax2+2} {ay2-28} A 28 28 0 0 1 {ax2+2} {ay2+28} C {ax2+12} {ay2+12}, {ax2+12} {ay2-12}, {ax2+2} {ay2-28} Z" fill="#1e293b"/>')
    parts.append(f'<ellipse cx="{ax2-10}" cy="{ay2-10}" rx="7" ry="5" fill="#f8fafc"/>')
    parts.append(f'<path d="M {ax2} {ay2-24} Q {ax2+4} {ay2-38} {ax2+10} {ay2-42}" fill="none" stroke="#0f172a" stroke-width="2"/>')
    parts.append(f'<text x="{x2+pw/2}" y="{py+ph+18}" text-anchor="middle" class="lbl">Stage 2: Monochrome Value Map</text>')
    parts.append(f'<text x="{x2+pw/2}" y="{py+ph+33}" text-anchor="middle" class="xs">Group all shadows into one dark shape</text>')
    parts.append(f'<text x="{x2+pw/2}" y="{py+ph+46}" text-anchor="middle" class="xs">(Light, Midtone &amp; Dark read across room)</text>')

    # Arrow 2 -> 3
    parts.append(f'<text x="504" y="{py+ph/2+5}" text-anchor="middle" font-size="18" font-weight="700" fill="{BLUE}">&#8594;</text>')

    # ---- STAGE 3: Limited-Palette Color Finish ----
    x3 = xs[2]
    parts.append(f'<rect x="{x3}" y="{py}" width="{pw}" height="{ph}" rx="6" fill="url(#bgWarm)" stroke="{GREEN}" stroke-width="2"/>')
    # Warm-lit background gradient & cool dark left wall
    parts.append(f'<polygon points="{x3},{py} {x3+110},{py} {x3+84},{py+144} {x3},{py+144}" fill="#1e293b"/>')
    # Warm wooden table plane
    parts.append(f'<rect x="{x3}" y="{py+144}" width="{pw}" height="{ph-144}" fill="#fef3c7"/>')
    # Cool blue-slate folded cloth draping across foreground
    parts.append(f'<polygon points="{x3+4},{py+182} {x3+82},{py+156} {x3+156},{py+168} {x3+220},{py+148} {x3+220},{py+198} {x3+4},{py+198}" fill="#64748b"/>')
    parts.append(f'<polygon points="{x3+4},{py+188} {x3+88},{py+166} {x3+154},{py+176} {x3+220},{py+162} {x3+220},{py+198} {x3+4},{py+198}" fill="#334155"/>')
    # Cool violet-blue cast shadow under objects
    parts.append(f'<ellipse cx="{x3+136}" cy="{py+160}" rx="74" ry="14" fill="#1e1b4b" fill-opacity="0.72"/>')
    parts.append(f'<ellipse cx="{x3+148}" cy="{py+166}" rx="22" ry="5" fill="#090d16"/>')
    # Warm cream ceramic mug with cool shadow side & subtle rim highlight
    mx3, my3 = x3 + 88, py + 54
    parts.append(f'<path d="M {mx3-34} {my3+18} C {mx3-56} {my3+18}, {mx3-56} {my3+72}, {mx3-32} {my3+72}" fill="none" stroke="#fef3c7" stroke-width="6.5" stroke-linecap="round"/>')
    parts.append(f'<path d="M {mx3-34} {my3} L {mx3-31} {my3+96} A 31 10 0 0 0 {mx3+31} {my3+96} L {mx3+34} {my3} Z" fill="url(#mugColor)"/>')
    parts.append(f'<ellipse cx="{mx3}" cy="{my3}" rx="34" ry="11" fill="#fffbeb" stroke="#78716c" stroke-width="1"/>')
    parts.append(f'<ellipse cx="{mx3}" cy="{my3}" rx="28" ry="8" fill="#451a03"/>')
    # Crisp white ceramic specular gleam on mug left edge
    parts.append(f'<rect x="{mx3-25}" y="{my3+18}" width="5" height="62" rx="2.5" fill="#ffffff" fill-opacity="0.85"/>')
    # High-chroma red apple focal point with warm highlight + cool shadow
    ax3, ay3 = x3 + 148, py + 138
    parts.append(f'<circle cx="{ax3}" cy="{ay3}" r="28" fill="url(#appleColor)"/>')
    parts.append(f'<ellipse cx="{ax3-10}" cy="{ay3-11}" rx="6" ry="4" transform="rotate(-25 {ax3-10} {ay3-11})" fill="#ffffff" fill-opacity="0.9"/>')
    parts.append(f'<path d="M {ax3} {ay3-24} Q {ax3+4} {ay3-38} {ax3+10} {ay3-42}" fill="none" stroke="#451a03" stroke-width="2.2" stroke-linecap="round"/>')
    parts.append(f'<text x="{x3+pw/2}" y="{py+ph+18}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{GREEN}">Stage 3: Limited-Palette Color</text>')
    parts.append(f'<text x="{x3+pw/2}" y="{py+ph+33}" text-anchor="middle" class="xs">Warm lights, cool shadows, crisp focal edge</text>')
    parts.append(f'<text x="{x3+pw/2}" y="{py+ph+46}" text-anchor="middle" class="xs">(Stop while brushwork still feels fresh!)</text>')

    return svg_wrap(w, h, "\n  ".join(parts), defs)


def main() -> None:
    generators = {
        "fig01_graphite_value_scale.svg": fig01_graphite_value_scale,
        "fig02_3d_primitives.svg": fig02_3d_primitives,
        "fig03_perspective_ellipses.svg": fig03_perspective_ellipses,
        "fig04_light_shadow_sphere.svg": fig04_light_shadow_sphere,
        "fig05_notan_thumbnails.svg": fig05_notan_thumbnails,
        "fig06_hue_value_chroma.svg": fig06_hue_value_chroma,
        "fig07_split_primary_wheel.svg": fig07_split_primary_wheel,
        "fig08_brush_shapes.svg": fig08_brush_shapes,
        "fig09_head_proportions.svg": fig09_head_proportions,
        "fig10_still_life_stages.svg": fig10_still_life_stages,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    for fname, fn in generators.items():
        path = OUT / fname
        path.write_text(fn(), encoding="utf-8")
        print(f"Wrote {path} ({path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
