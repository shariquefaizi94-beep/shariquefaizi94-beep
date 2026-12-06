"""Build the profile activity card from public repository metadata (standard library only)."""
import argparse
import html
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

OWNER = "shariquefaizi94-beep"
PROJECTS = [
  [
    "traceproof",
    "TraceProof",
    "Audit & evidence",
    "50 release tests · CLI / MCP"
  ],
  [
    "AgentDelta",
    "AgentDelta",
    "Agent release evaluation",
    "12 synthetic trials · 4 variants"
  ],
  [
    "RecoveryTwin-AI",
    "RecoveryTwin AI",
    "Incident simulation",
    "3 synthetic incident scenarios"
  ],
  [
    "jarproof",
    "JarProof",
    "Java reverse engineering",
    "13 demo claims evaluated"
  ],
  [
    "migrateproof",
    "MigrateProof",
    "Java migration safety",
    "260 demo inputs compared"
  ],
  [
    "production-ai-engineering-playbook",
    "AI Engineering Playbook",
    "Learning & reference labs",
    "60 offline checks"
  ]
]

def fetch():
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-activity"}
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    rows = []
    for slug, *_ in PROJECTS:
        with urlopen(Request(f"https://api.github.com/repos/{OWNER}/{slug}", headers=headers), timeout=20) as response:
            rows.append(json.load(response))
    return rows

def render(rows):
    def esc(value):
        return html.escape(str(value), quote=True)
    by_slug = {row["name"]: row for row in rows}
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="410" viewBox="0 0 1000 410" role="img" aria-labelledby="title desc">',
        '<title id="title">Open-source engineering activity</title>',
        '<desc id="desc">Six featured repositories with their focus, documented demo evidence and last GitHub push dates.</desc>',
        '<rect width="1000" height="410" rx="17" fill="#0D1D2D"/>',
        '<g font-family="Arial,Helvetica,sans-serif">',
        '<text x="30" y="38" font-size="21" font-weight="bold" fill="#F1F7FA">Open-source engineering activity</text>',
        '<text x="30" y="61" font-size="13" fill="#9EBACB">Documented demonstrations · public repository metadata</text>',
        '<text x="970" y="38" text-anchor="end" font-size="12" fill="#7CE2C6">WEEKLY REFRESH</text>']
    for i, (slug, name, focus, evidence) in enumerate(PROJECTS):
        row = by_slug[slug]
        x, y = 30 + (i % 2) * 480, 82 + (i // 2) * 96
        pushed = row["pushed_at"][:10]
        out.extend([
            f'<rect x="{x}" y="{y}" width="460" height="84" rx="9" fill="#142837" stroke="#2D4657"/>',
            f'<rect x="{x+13}" y="{y+14}" width="4" height="28" rx="2" fill="#7CE2C6"/>',
            f'<text x="{x+28}" y="{y+26}" fill="#F1F7FA" font-size="17" font-weight="bold">{esc(name)}</text>',
            f'<text x="{x+28}" y="{y+45}" fill="#A7C6D3" font-size="13">{esc(focus)}</text>',
            f'<text x="{x+28}" y="{y+67}" fill="#7CE2C6" font-size="13">{esc(evidence)}</text>',
            f'<text x="{x+447}" y="{y+23}" fill="#9EBACB" text-anchor="end" font-size="10">LAST PUSH</text>',
            f'<text x="{x+447}" y="{y+40}" fill="#E0EDF2" text-anchor="end" font-size="12">{esc(pushed)}</text>',
        ])
    out.extend(['<text x="30" y="389" font-size="12" fill="#9EBACB">Demo counts are documented fixtures, not production benchmarks. Dates are from GitHub.</text>', '</g></svg>'])
    return "\n".join(out) + "\n"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Optional JSON snapshot for offline testing.")
    parser.add_argument("--output", type=Path, default=Path("assets/profile-metrics.svg"))
    args = parser.parse_args()
    rows = json.loads(args.input.read_text()) if args.input else fetch()
    svg = render(rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(svg, encoding="utf-8")

if __name__ == "__main__":
    main()
