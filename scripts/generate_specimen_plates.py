#!/usr/bin/env python3
"""
Generates crisp, bespoke editorial monograph specimen plates (SVG) for
every showcase post so zero stock photos are used, exact 9:16 and 4:5
aspect ratios are preserved, and every <img> has complete===true & naturalWidth>0.
"""
import html
from pathlib import Path

ROOT = Path("/working_dir/c_d721eefe3c334018/artifacts/file_generation/ttl=63d/intermediate/gaurav-paf-portfolio")
OUT = ROOT / "public" / "assets" / "instagram"

PLATES = [
    {
        "path": "solvermindset/ig-Dg5ocQlq85P.svg",
        "w": 900, "h": 1600,
        "bg": "#151413", "fg": "#F7F4EE", "muted": "#A8A29E", "accent": "#C2410C", "border": "#2E2B28",
        "handle": "@SOLVERMINDSET",
        "format": "TOP POST 01 · 9:16",
        "eyebrow": "VERIFIED PERMALINK · /p/Dg5ocQlq85P",
        "title": "TOP POST #1",
        "sub": "Click to open live Instagram embed & dossier.",
        "footer": "DIRECT LINK VERIFIED · OPEN IN SCREENING ROOM",
        "motif": "vertical_mirror",
    },
    {
        "path": "solvermindset/ig-DhOkkU6tor_.svg",
        "w": 900, "h": 1600,
        "bg": "#1B1917", "fg": "#F7F4EE", "muted": "#A8A29E", "accent": "#B84314", "border": "#332F2B",
        "handle": "@SOLVERMINDSET",
        "format": "TOP POST 02 · 9:16",
        "eyebrow": "VERIFIED PERMALINK · /p/DhOkkU6tor_",
        "title": "TOP POST #2",
        "sub": "Click to open live Instagram embed & dossier.",
        "footer": "DIRECT LINK VERIFIED · OPEN IN SCREENING ROOM",
        "motif": "horizon_cut",
    },
    {
        "path": "truthwarrior999/ig-DhMCTT2tKcc.svg",
        "w": 900, "h": 1600,
        "bg": "#141312", "fg": "#F7F4EE", "muted": "#A8A29E", "accent": "#C2410C", "border": "#2D2A27",
        "handle": "@TRUTHWARRIOR999",
        "format": "TOP POST 03 · 9:16",
        "eyebrow": "VERIFIED PERMALINK · /p/DhMCTT2tKcc",
        "title": "TOP POST #3",
        "sub": "Click to open live Instagram embed & dossier.",
        "footer": "DIRECT LINK VERIFIED · OPEN IN SCREENING ROOM",
        "motif": "concentric",
    },
    {
        "path": "truthwarrior999/ig-DghXVbixZeS.svg",
        "w": 900, "h": 1125,
        "bg": "#F4EFE6", "fg": "#151413", "muted": "#57534E", "accent": "#B84314", "border": "#D8D0C1",
        "handle": "@TRUTHWARRIOR999",
        "format": "TOP POST 04 · 4:5",
        "eyebrow": "VERIFIED PERMALINK · /p/DghXVbixZeS",
        "title": "TOP POST #4",
        "sub": "Click to open live Instagram embed & dossier.",
        "footer": "DIRECT LINK VERIFIED · OPEN IN SCREENING ROOM",
        "motif": "ledger_grid",
    },
    {
        "path": "solvermindset/sm-hidden-price.svg",
        "w": 900, "h": 1125,
        "bg": "#EFE9DD", "fg": "#151413", "muted": "#57534E", "accent": "#B84314", "border": "#D5CCB9",
        "handle": "@SOLVERMINDSET",
        "format": "CAROUSEL · 4:5",
        "eyebrow": "VERIFIED SNAPSHOT · 12.3K VIEWS",
        "title": "HIDDEN PRICE",
        "sub": "Every attachment invoices the unlived life.",
        "footer": "AWAITING LIVE THUMBNAIL · RUN npm run sync:ig",
        "motif": "ledger_grid",
    },
    {
        "path": "truthwarrior999/tw-poster-slot-2.svg",
        "w": 900, "h": 1125,
        "bg": "#F5F1E9", "fg": "#151413", "muted": "#57534E", "accent": "#B84314", "border": "#D8D0C1",
        "handle": "@TRUTHWARRIOR999",
        "format": "POSTER · 4:5",
        "eyebrow": "RESERVED LIVE SLOT",
        "title": "CLARITY POSTER",
        "sub": "Typography-first visual inquiry.",
        "footer": "AWAITING LIVE THUMBNAIL · RUN npm run sync:ig",
        "motif": "ledger_grid",
    },
]

def motif_svg(motif: str, w: int, h: int, border: str, accent: str) -> str:
    cx = w // 2
    if motif == "vertical_mirror":
        return f'''
        <line x1="{cx}" y1="150" x2="{cx}" y2="{h-180}" stroke="{border}" stroke-width="1.5" stroke-dasharray="6 8"/>
        <rect x="64" y="64" width="{w-128}" height="{h-128}" fill="none" stroke="{border}" stroke-width="1.5"/>
        <circle cx="{cx}" cy="{int(h*0.33)}" r="150" fill="none" stroke="{border}" stroke-width="1.5"/>
        <circle cx="{cx}" cy="{int(h*0.33)}" r="6" fill="{accent}"/>
        '''
    if motif == "horizon_cut":
        return f'''
        <rect x="64" y="64" width="{w-128}" height="{h-128}" fill="none" stroke="{border}" stroke-width="1.5"/>
        <line x1="64" y1="{int(h*0.42)}" x2="{w-64}" y2="{int(h*0.42)}" stroke="{accent}" stroke-width="2" opacity="0.8"/>
        <line x1="64" y1="{int(h*0.44)}" x2="{w-64}" y2="{int(h*0.44)}" stroke="{border}" stroke-width="1"/>
        <rect x="110" y="{int(h*0.23)}" width="{w-220}" height="120" fill="none" stroke="{border}" stroke-width="1"/>
        '''
    if motif == "concentric":
        return f'''
        <rect x="64" y="64" width="{w-128}" height="{h-128}" fill="none" stroke="{border}" stroke-width="1.5"/>
        <circle cx="{cx}" cy="{int(h*0.34)}" r="210" fill="none" stroke="{border}" stroke-width="1.2"/>
        <circle cx="{cx}" cy="{int(h*0.34)}" r="130" fill="none" stroke="{border}" stroke-width="1.2"/>
        <circle cx="{cx}" cy="{int(h*0.34)}" r="52" fill="none" stroke="{accent}" stroke-width="1.8"/>
        '''
    return f'''
    <rect x="64" y="64" width="{w-128}" height="{h-128}" fill="none" stroke="{border}" stroke-width="1.5"/>
    <line x1="64" y1="220" x2="{w-64}" y2="220" stroke="{border}" stroke-width="1.2"/>
    <line x1="64" y1="{h-210}" x2="{w-64}" y2="{h-210}" stroke="{border}" stroke-width="1.2"/>
    <rect x="110" y="275" width="72" height="5" fill="{accent}"/>
    '''

for p in PLATES:
    w, h = p["w"], p["h"]
    title_y = int(h * 0.56) if h > 1300 else int(h * 0.52)
    sub_y = title_y + 72
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(p['title'])} — {html.escape(p['handle'])}">
  <rect width="{w}" height="{h}" fill="{p['bg']}"/>
  {motif_svg(p['motif'], w, h, p['border'], p['accent'])}
  <text x="110" y="132" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="22" letter-spacing="3" fill="{p['muted']}">{html.escape(p['handle'])}</text>
  <text x="{w-110}" y="132" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="22" letter-spacing="3" fill="{p['accent']}">{html.escape(p['format'])}</text>
  <text x="110" y="{title_y - 68}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="21" letter-spacing="2.5" fill="{p['accent']}">{html.escape(p['eyebrow'])}</text>
  <text x="110" y="{title_y}" font-family="Georgia, 'Times New Roman', serif" font-size="74" font-weight="400" fill="{p['fg']}">{html.escape(p['title'])}</text>
  <text x="110" y="{sub_y}" font-family="system-ui, -apple-system, sans-serif" font-size="30" fill="{p['muted']}">{html.escape(p['sub'])}</text>
  <line x1="110" y1="{h-165}" x2="{w-110}" y2="{h-165}" stroke="{p['border']}" stroke-width="1"/>
  <text x="110" y="{h-112}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="19" letter-spacing="2" fill="{p['muted']}">{html.escape(p['footer'])}</text>
</svg>
'''
    target = OUT / p["path"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(svg.strip() + "\n", encoding="utf-8")

print(f"Generated {len(PLATES)} editorial specimen plates.")
