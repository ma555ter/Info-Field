import math
import os

os.makedirs("viz", exist_ok=True)

def build_svg():
    w, h = 920, 430
    cx, cy = 225, 230
    R = 125

    # Triangle vertices (outer 3 nodes of Fano plane)
    pts = {}
    angles = [-90, 30, 150]  # Top (0), Bottom-Right (1), Bottom-Left (2)
    for idx, deg in enumerate(angles):
        rad = math.radians(deg)
        pts[idx] = (cx + R * math.cos(rad), cy + R * math.sin(rad))

    # Midpoints of the 3 sides (nodes 3, 4, 5)
    pts[3] = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
    pts[4] = ((pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2)
    pts[5] = ((pts[2][0] + pts[0][0]) / 2, (pts[2][1] + pts[0][1]) / 2)
    # Center centroid (node 6)
    pts[6] = (cx, cy)

    svg = [
        f'<svg xmlns="http://w3.org" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#0d1117" rx="10"/>',
        '<rect x="10" y="10" width="900" height="410" fill="none" stroke="#30363d" stroke-width="1.5" rx="8"/>',
        '<text x="460" y="38" fill="#f0f6fc" font-family="Arial, sans-serif" font-size="16" font-weight="bold" text-anchor="middle" letter-spacing="1">INFO-FIELD  •  FANO-HAMMING [7,4,3] &amp; LANDAUER-CARLSTROM TRANSPORT</text>',
        '<line x1="30" y1="52" x2="890" y2="52" stroke="#21262d" stroke-width="1"/>',

        # Left Panel: Fano Plane [7,4,3] Self-Correction
        '<text x="225" y="76" fill="#58a6ff" font-family="Consolas, monospace" font-size="12" font-weight="bold" text-anchor="middle">FANO PLANE PG(2,2) — [7,4,3] SELF-HEALING</text>',
        # Outer triangle sides
        f'<polygon points="{pts[0][0]:.1f},{pts[0][1]:.1f} {pts[1][0]:.1f},{pts[1][1]:.1f} {pts[2][0]:.1f},{pts[2][1]:.1f}" fill="none" stroke="#388bfd" stroke-width="1.8" stroke-opacity="0.7"/>',
        # 3 Medians (highlighting the one through error node e4)
        f'<line x1="{pts[0][0]:.1f}" y1="{pts[0][1]:.1f}" x2="{pts[4][0]:.1f}" y2="{pts[4][1]:.1f}" stroke="#ff7b72" stroke-width="2.2" stroke-dasharray="4,2"/>',
        f'<line x1="{pts[1][0]:.1f}" y1="{pts[1][1]:.1f}" x2="{pts[5][0]:.1f}" y2="{pts[5][1]:.1f}" stroke="#388bfd" stroke-width="1.5" stroke-opacity="0.6"/>',
        f'<line x1="{pts[2][0]:.1f}" y1="{pts[2][1]:.1f}" x2="{pts[3][0]:.1f}" y2="{pts[3][1]:.1f}" stroke="#388bfd" stroke-width="1.5" stroke-opacity="0.6"/>',
        # Inscribed circle through midpoints (3, 4, 5) - highlighted as broken check
        f'<circle cx="{cx}" cy="{cy}" r="{R * 0.5:.1f}" fill="none" stroke="#ff7b72" stroke-width="2" stroke-dasharray="4,2"/>',
        # Highlight bottom side (1-4-2) as 3rd broken check
        f'<line x1="{pts[1][0]:.1f}" y1="{pts[1][1]:.1f}" x2="{pts[2][0]:.1f}" y2="{pts[2][1]:.1f}" stroke="#ff7b72" stroke-width="2.4"/>',
    ]

    for idx, (px, py) in pts.items():
        is_err = (idx == 4)
        fill = "#ff7b72" if is_err else "#58a6ff"
        r_node = 8.5 if is_err else 6.5
        svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r_node}" fill="{fill}" stroke="#0d1117" stroke-width="1.5"/>')
        lbl = f"e{idx} (!)" if is_err else f"e{idx}"
        dy = -12 if idx == 0 else (18 if idx in [1, 2, 4] else -10)
        svg.append(f'<text x="{px:.1f}" y="{py + dy:.1f}" fill="#f0f6fc" font-family="Consolas, monospace" font-size="11" font-weight="bold" text-anchor="middle">{lbl}</text>')

    svg.append('<text x="225" y="395" fill="#8b949e" font-family="Consolas, monospace" font-size="11" text-anchor="middle">3 Broken Parity Lines Intersect Uniquely at e4 → Auto-Flip</text>')

    # Divider
    svg.append('<line x1="455" y1="65" x2="455" y2="405" stroke="#21262d" stroke-width="1.5"/>')

    # Right Panel: Landauer-Carlstrom Reversible Transport
    svg.append('<text x="680" y="76" fill="#d29922" font-family="Consolas, monospace" font-size="12" font-weight="bold" text-anchor="middle">LANDAUER-CARLSTROM REVERSIBLE TRANSPORT</text>')
    bx, by, bw, bh = 495, 100, 370, 255
    svg.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#161b22" stroke="#30363d" stroke-width="1" rx="6"/>')

    # Classical Landauer irreversible line (rising heat)
    svg.append(f'<line x1="{bx+25}" y1="{by+210}" x2="{bx+345}" y2="{by+45}" stroke="#ff7b72" stroke-width="2.5" stroke-dasharray="5,3"/>')
    svg.append(f'<text x="{bx+340}" y="{by+35}" fill="#ff7b72" font-family="Consolas, monospace" font-size="11" font-weight="bold" text-anchor="end">Classical Erasure: Q = N·kT·ln(2)</text>')

    # Carlstrom Mobius reversible wave (0 net dissipation, 72 Omega resets)
    wave_pts = []
    for i in range(61):
        u = i / 60.0
        wx = bx + 25 + u * 320
        wy = (by + 165) - 28 * abs(math.sin(u * 6 * math.pi))
        wave_pts.append(f"{wx:.1f},{wy:.1f}")
    svg.append(f'<polyline points="{" ".join(wave_pts)}" fill="none" stroke="#3fb950" stroke-width="2.8"/>')
    svg.append(f'<line x1="{bx+25}" y1="{by+165}" x2="{bx+345}" y2="{by+165}" stroke="#8b949e" stroke-width="1" stroke-dasharray="2,2"/>')
    svg.append(f'<text x="{bx+340}" y="{by+185}" fill="#3fb950" font-family="Consolas, monospace" font-size="11" font-weight="bold" text-anchor="end">Möbius Carlstrom (0/0 = Ω): ΔQ = 0</text>')

    # Formula callout box inside right panel
    svg.append(f'<rect x="{bx+25}" y="{by+200}" width="320" height="40" fill="#0d1117" stroke="#d29922" stroke-width="1" rx="4"/>')
    svg.append(f'<text x="{bx+185}" y="{by+217}" fill="#f0f6fc" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">Memory (k21) !i Rapidity (k24)  |  v_g / c = 7/8</text>')
    svg.append(f'<text x="{bx+185}" y="{by+232}" fill="#d29922" font-family="Consolas, monospace" font-size="10.5" text-anchor="middle">72 Ω-Resets: xor [rdi+12], ecx (No Bit Erasure)</text>')

    svg.append('<text x="680" y="395" fill="#8b949e" font-family="Consolas, monospace" font-size="11" text-anchor="middle">504 Cells (252 L1 Cache Lines) • Zero Thermal Dissipation</text>')
    svg.append('</svg>')

    with open("viz/info_field_fano_hamming.svg", "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print("SVG generated: viz/info_field_fano_hamming.svg")

if __name__ == "__main__":
    build_svg()
