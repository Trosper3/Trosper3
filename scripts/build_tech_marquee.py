"""Build assets/tech-marquee.svg: a slow, horizontally scrolling strip of technology icons.

GitHub serves README images through its image proxy, which blocks external files inside an
SVG, so each icon is downloaded once from skillicons.dev and embedded as a data URI.
Run from the repository root:  python scripts/build_tech_marquee.py
"""
import base64
import urllib.request
from pathlib import Path

ICONS = [
    "cs", "dotnet", "cpp", "c", "py", "ts", "js", "kotlin", "java", "lua", "html", "css",
    "react", "nextjs", "materialui", "d3", "vite", "fastapi", "mysql", "postgres",
    "androidstudio", "cmake", "godot", "blender", "docker", "githubactions", "aws",
    "linux", "git", "github", "vscode", "visualstudio", "obsidian",
]
SIZE, GAP, HEIGHT, WIDTH = 32, 14, 44, 960
SECONDS_PER_ICON = 1.6   # slow, so it reads as a background detail

def fetch(name):
    url = f"https://skillicons.dev/icons?i={name}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (readme-asset-builder)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read()
    if len(data) < 400:   # the service returns a tiny empty SVG for unknown names
        raise SystemExit(f"Unknown icon: {name}")
    return base64.b64encode(data).decode()

def main():
    step = SIZE + GAP
    strip = len(ICONS) * step
    y = (HEIGHT - SIZE) // 2
    data = [fetch(name) for name in ICONS]
    body = []
    for copy in (0, 1):   # two copies side by side so the loop is seamless
        for i, icon in enumerate(data):
            x = copy * strip + i * step
            body.append(f'<image x="{x}" y="{y}" width="{SIZE}" height="{SIZE}" href="data:image/svg+xml;base64,{icon}"/>')
    duration = len(ICONS) * SECONDS_PER_ICON
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="Technologies I've worked with">
  <title>Technologies I've worked with</title>
  <style>
    .track {{ animation: scroll {duration:.0f}s linear infinite; }}
    @keyframes scroll {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-{strip}px); }} }}
    @media (prefers-reduced-motion: reduce) {{ .track {{ animation: none; }} }}
  </style>
  <defs>
    <linearGradient id="fade" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.08" stop-color="#fff" stop-opacity="1"/>
      <stop offset="0.92" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <mask id="edges"><rect width="{WIDTH}" height="{HEIGHT}" fill="url(#fade)"/></mask>
  </defs>
  <g mask="url(#edges)">
    <g class="track">
      {chr(10).join("      " + b for b in body).lstrip()}
    </g>
  </g>
</svg>
'''
    out = Path(__file__).resolve().parent.parent / "assets" / "tech-marquee.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"Wrote {out} ({len(svg)//1024} KB, {len(ICONS)} icons, {duration:.0f}s loop)")

if __name__ == "__main__":
    main()
