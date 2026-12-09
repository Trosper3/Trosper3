"""Build assets/header-dark.svg and assets/header-light.svg from assets/header-base.svg.

The text uses GitHub's own text colors (near-white on dark, near-black on light); the README
shows the right file with <picture> and prefers-color-scheme. Each adds a faint background network.

Nodes stay in the left and right margins, clear of the title and subtitle. A few small pulses
travel along edges; visitors with reduced motion see only the still network.
Run from the repository root:  python scripts/build_header_network.py
"""
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
H = 160
SIDES = [(10, 112), (848, 950)]      # x ranges kept clear of the text
NODES_PER_SIDE, MIN_GAP, MAX_EDGE, PULSES = 10, 26, 70, 6

def build(seed=11):
    rng = random.Random(seed)
    nodes = []
    for lo, hi in SIDES:
        side, tries = [], 0
        while len(side) < NODES_PER_SIDE and tries < 2000:
            tries += 1
            p = (rng.uniform(lo, hi), rng.uniform(10, H - 10))
            if all(math.dist(p, q) > MIN_GAP for q in side):
                side.append(p)
        nodes += side
    edges = set()
    for i, p in enumerate(nodes):
        near = sorted((math.dist(p, q), j) for j, q in enumerate(nodes) if j != i)
        for d, j in near[:2]:
            if d < MAX_EDGE:
                edges.add(tuple(sorted((i, j))))
    edges = sorted(edges)
    lines = "\n      ".join(
        f'<line x1="{nodes[a][0]:.0f}" y1="{nodes[a][1]:.0f}" x2="{nodes[b][0]:.0f}" y2="{nodes[b][1]:.0f}"/>'
        for a, b in edges)
    dots = "\n      ".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2"/>' for x, y in nodes)
    pulses = []
    for k, (a, b) in enumerate(rng.sample(edges, min(PULSES, len(edges)))):
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        dur, begin = 3 + k % 3, f"{k * 1.1:.1f}s"
        anim = f'dur="{dur}s" begin="{begin}" repeatCount="indefinite"'
        pulses.append(
            f'<circle class="pulse" r="2.2" cx="{x1:.0f}" cy="{y1:.0f}" opacity="0">'
            f'<animate attributeName="cx" values="{x1:.0f};{x2:.0f}" {anim}/>'
            f'<animate attributeName="cy" values="{y1:.0f};{y2:.0f}" {anim}/>'
            f'<animate attributeName="opacity" values="0;0.9;0.9;0" keyTimes="0;0.2;0.8;1" {anim}/></circle>')
    group = f'''  <g class="net" aria-hidden="true">
    <g class="edges">
      {lines}
    </g>
    <g class="nodes">
      {dots}
    </g>
    <g class="pulses">
      {(chr(10) + "      ").join(pulses)}
    </g>
  </g>

'''
    css = '''
    /* Faint background network in the side margins, low contrast on light and dark themes. */
    .net .edges line { stroke: #7D8590; stroke-width: 1; stroke-opacity: 0.25; }
    .net .nodes circle { fill: #7D8590; fill-opacity: 0.4; }
    .net .pulse { fill: #58A6FF; }
    @media (prefers-reduced-motion: reduce) { .net .pulses { display: none; } }
'''
    base = (ROOT / "assets" / "header-base.svg").read_text(encoding="utf-8")
    net = base.replace("  </style>", css + "  </style>").replace('  <text class="name"', group + '  <text class="name"', 1)
    # GitHub's default text colors: dark theme #E6EDF3, light theme #1F2328.
    for theme, text, pulse in (("dark", "#E6EDF3", "#58A6FF"), ("light", "#1F2328", "#0969DA")):
        out = net.replace("fill: #7D8590; }", f"fill: {text}; }}").replace("stroke: #7D8590; stroke-width: 3", f"stroke: {text}; stroke-width: 3")
        out = out.replace("fill: #58A6FF;", f"fill: {pulse};")
        (ROOT / "assets" / f"header-{theme}.svg").write_text(out, encoding="utf-8")
    print(f"Wrote assets/header-dark.svg and header-light.svg: {len(nodes)} nodes, {len(edges)} edges, {len(pulses)} pulses")

if __name__ == "__main__":
    build()
