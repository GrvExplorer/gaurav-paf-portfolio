#!/usr/bin/env python3
"""
Builds the self-contained single-file Canvas HTML portfolio (v6):
- Zero instructional UI copy (communicates affordances visually via icons, hover lift, active states, and clean counters)
- Animated dark shimmer skeleton loaders on every Instagram embed until fully loaded
- Single seamless outer border on hero stage, showcase cards, and dark-room modal (zero border-inside-a-border)
- One-click media interaction + autoplay permission + immediate auto-pause when clicking away, switching videos, or closing modal
- Crisp sans typography (Plus Jakarta Sans + DM Sans + JetBrains Mono + Noto Sans Devanagari)
- Smooth scroll-reveal choreography across all sections and reel details
"""
import json
from pathlib import Path

ROOT = Path("/working_dir/c_d721eefe3c334018/artifacts/file_generation/ttl=63d/intermediate/gaurav-paf-portfolio")
OUT_HTML = Path("/working_dir/c_d721eefe3c334018/artifacts/file_generation/ttl=63d/output/gaurav-paf-portfolio.html")

profile = json.loads((ROOT / "src" / "data" / "profile.json").read_text(encoding="utf-8"))
dataset = json.loads((ROOT / "src" / "data" / "instagram-posts.json").read_text(encoding="utf-8"))

profile_json = json.dumps(profile, ensure_ascii=False).replace("</", "<\\/")
dataset_json = json.dumps(dataset, ensure_ascii=False).replace("</", "<\\/")

html_doc = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Gaurav — Acharya Prashant Foundation 7-Day Social Media Bootcamp</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=JetBrains+Mono:wght@400;500;600&family=Noto+Sans+Devanagari:wght@400;500;600&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --canvas: #F7F4EE;
      --surface: #FDFBF7;
      --hairline: #E5DFD3;
      --hairline-strong: #C8BFB0;
      --ink: #151413;
      --stone: #57534E;
      --vermilion: #B84314;
      --vermilion-hover: #9A3610;
      --cinema: #11100F;
      --cinema-surface: #181614;
      --cinema-border: #2C2926;
      --cinema-muted: #A8A29E;
      --cinema-soft: #D6D3D1;
      --cinema-accent: #E07A4F;
      --radius-btn: 8px;
      --radius-card: 10px;
      --radius-chip: 6px;
      --ease-editorial: cubic-bezier(0.22, 1, 0.36, 1);
      --font-display: 'Plus Jakarta Sans', 'Noto Sans Devanagari', system-ui, -apple-system, sans-serif;
      --font-sans: 'DM Sans', 'Noto Sans Devanagari', system-ui, -apple-system, sans-serif;
      --font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
    }}

    *, *::before, *::after {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      margin: 0;
      background-color: var(--canvas);
      color: var(--ink);
      font-family: var(--font-sans);
      font-size: 16px;
      line-height: 1.62;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
    }}
    a {{ color: inherit; }}
    button {{ font-family: inherit; cursor: pointer; }}
    :focus-visible {{
      outline: 2px solid var(--vermilion);
      outline-offset: 2px;
    }}

    .container {{
      width: 100%;
      max-width: 1152px;
      margin: 0 auto;
      padding: 0 20px;
    }}
    @media (min-width: 640px) {{
      .container {{ padding: 0 32px; }}
    }}

    /* Smooth Scroll-Reveal Motion System */
    [data-reveal] {{
      opacity: 0;
      transform: translate3d(0, 26px, 0);
      transition:
        opacity 760ms var(--ease-editorial),
        transform 760ms var(--ease-editorial);
      transition-delay: var(--reveal-delay, 0ms);
      will-change: opacity, transform;
    }}
    [data-reveal="scale"] {{
      opacity: 0;
      transform: translate3d(0, 22px, 0) scale(0.985);
      transition:
        opacity 820ms var(--ease-editorial),
        transform 820ms var(--ease-editorial);
      transition-delay: var(--reveal-delay, 0ms);
      will-change: opacity, transform;
    }}
    [data-reveal="left"] {{
      opacity: 0;
      transform: translate3d(-18px, 0, 0);
      transition:
        opacity 720ms var(--ease-editorial),
        transform 720ms var(--ease-editorial);
      transition-delay: var(--reveal-delay, 0ms);
      will-change: opacity, transform;
    }}
    [data-reveal].is-revealed {{
      opacity: 1;
      transform: translate3d(0, 0, 0) scale(1);
    }}

    .work-card .card-detail-step {{
      opacity: 0;
      transform: translate3d(0, 12px, 0);
      transition:
        opacity 560ms var(--ease-editorial),
        transform 560ms var(--ease-editorial);
    }}
    .work-card.is-revealed .card-detail-step {{
      opacity: 1;
      transform: translate3d(0, 0, 0);
    }}
    .work-card.is-revealed .card-detail-step:nth-child(1) {{ transition-delay: 80ms; }}
    .work-card.is-revealed .card-detail-step:nth-child(2) {{ transition-delay: 140ms; }}
    .work-card.is-revealed .card-detail-step:nth-child(3) {{ transition-delay: 200ms; }}
    .work-card.is-revealed .card-detail-step:nth-child(4) {{ transition-delay: 260ms; }}
    .work-card.is-revealed .card-detail-step:nth-child(5) {{ transition-delay: 320ms; }}
    .work-card.is-revealed .card-detail-step:nth-child(6) {{ transition-delay: 380ms; }}

    @keyframes panelFadeIn {{
      from {{ opacity: 0; transform: translate3d(0, 10px, 0); }}
      to {{ opacity: 1; transform: translate3d(0, 0, 0); }}
    }}
    .panel-animate {{
      animation: panelFadeIn 420ms var(--ease-editorial) both;
    }}

    /* Dark Shimmer Skeleton Loader */
    @keyframes shimmerSweep {{
      0% {{ background-position: 200% 0; }}
      100% {{ background-position: -200% 0; }}
    }}
    .embed-skeleton {{
      position: absolute;
      inset: 0;
      z-index: 4;
      background:
        linear-gradient(110deg, #121110 25%, #211E1B 48%, #121110 72%);
      background-size: 240% 100%;
      animation: shimmerSweep 1.6s ease-in-out infinite;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 14px;
      pointer-events: none;
      transition: opacity 420ms var(--ease-editorial), visibility 420ms var(--ease-editorial);
    }}
    .embed-skeleton-ring {{
      width: 52px;
      height: 52px;
      border-radius: 50%;
      border: 1.5px solid rgba(255, 255, 255, 0.14);
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .embed-skeleton-tri {{
      width: 0;
      height: 0;
      margin-left: 4px;
      border-top: 8px solid transparent;
      border-bottom: 8px solid transparent;
      border-left: 13px solid rgba(255, 255, 255, 0.22);
    }}
    .embed-skeleton-bars {{
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 7px;
      width: 56%;
    }}
    .embed-skeleton-bar {{
      height: 8px;
      width: 100%;
      border-radius: 4px;
      background: rgba(255, 255, 255, 0.07);
    }}
    .embed-skeleton-bar--short {{ width: 62%; }}

    .dark-embed-stage.is-loaded .embed-skeleton,
    .modal-embed-stage.is-loaded .embed-skeleton {{
      opacity: 0;
      visibility: hidden;
    }}

    .progress-track {{
      position: fixed;
      top: 0; left: 0; right: 0;
      height: 2px;
      z-index: 60;
      pointer-events: none;
    }}
    .progress-bar {{
      height: 100%;
      width: 0%;
      background: var(--vermilion);
      transition: width 120ms linear;
    }}

    /* Header */
    .site-header {{
      position: sticky;
      top: 0;
      z-index: 40;
      background: rgba(247, 244, 238, 0.95);
      backdrop-filter: blur(8px);
      border-bottom: 1px solid var(--hairline);
    }}
    .header-inner {{
      height: 66px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }}
    .brand {{
      display: inline-flex;
      align-items: baseline;
      gap: 12px;
      text-decoration: none;
    }}
    .brand-name {{
      font-family: var(--font-display);
      font-size: 23px;
      font-weight: 700;
      line-height: 1;
      letter-spacing: -0.03em;
    }}
    .brand-sub {{
      font-family: var(--font-mono);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--stone);
      display: none;
    }}
    @media (min-width: 640px) {{ .brand-sub {{ display: inline; }} }}

    .nav-desktop {{
      display: none;
      align-items: center;
      gap: 28px;
      font-size: 14px;
      font-weight: 600;
      color: var(--stone);
    }}
    .nav-desktop a {{ text-decoration: none; transition: color 180ms var(--ease-editorial); }}
    .nav-desktop a:hover {{ color: var(--ink); }}
    .nav-cta {{
      padding: 9px 16px;
      background: var(--ink);
      color: var(--canvas) !important;
      font-family: var(--font-mono);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      border-radius: var(--radius-btn);
      transition: background-color 180ms var(--ease-editorial);
    }}
    .nav-cta:hover {{ background: var(--vermilion); }}
    @media (min-width: 820px) {{ .nav-desktop {{ display: flex; }} }}

    .mobile-toggle {{
      width: 40px; height: 40px;
      display: inline-flex; align-items: center; justify-content: center;
      border: 1px solid var(--hairline);
      background: var(--surface);
      color: var(--ink);
      border-radius: var(--radius-btn);
      font-family: var(--font-mono);
      font-size: 15px;
    }}
    @media (min-width: 820px) {{ .mobile-toggle {{ display: none; }} }}

    .mobile-drawer {{
      display: none;
      flex-direction: column;
      gap: 10px;
      padding: 16px 20px 20px;
      background: var(--surface);
      border-top: 1px solid var(--hairline);
    }}
    .mobile-drawer.is-open {{ display: flex; }}
    .mobile-drawer a {{
      text-decoration: none;
      padding: 6px 0;
      font-size: 15px;
      font-weight: 600;
    }}
    .mobile-drawer .nav-cta {{ text-align: center; margin-top: 4px; padding: 11px 16px; }}

    /* Typography */
    .eyebrow {{
      margin: 0;
      font-family: var(--font-mono);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.11em;
      color: var(--vermilion);
      font-weight: 600;
    }}
    .display-h1 {{
      margin: 16px 0 0;
      font-family: var(--font-display);
      font-size: clamp(34px, 4.8vw, 54px);
      font-weight: 700;
      line-height: 1.08;
      letter-spacing: -0.032em;
      color: var(--ink);
    }}
    .display-h2 {{
      margin: 10px 0 0;
      font-family: var(--font-display);
      font-size: clamp(27px, 3.6vw, 40px);
      font-weight: 700;
      line-height: 1.13;
      letter-spacing: -0.028em;
      color: var(--ink);
    }}
    .display-h3 {{
      margin: 0;
      font-family: var(--font-display);
      font-size: 21px;
      font-weight: 700;
      line-height: 1.24;
      letter-spacing: -0.022em;
      color: var(--ink);
    }}

    /* Sections */
    .section {{
      padding: 56px 0 64px;
      border-bottom: 1px solid var(--hairline);
    }}
    @media (min-width: 768px) {{
      .section {{ padding: 78px 0 90px; }}
    }}

    /* Hero */
    .hero-grid {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 40px;
      align-items: start;
    }}
    @media (min-width: 960px) {{
      .hero-grid {{
        grid-template-columns: minmax(0, 7fr) minmax(0, 5fr);
        gap: 48px;
      }}
    }}
    .hero-quote {{
      margin: 22px 0 0;
      padding-left: 16px;
      border-left: 2px solid var(--vermilion);
      color: var(--stone);
      font-size: 16px;
      font-weight: 500;
      line-height: 1.62;
    }}
    .hero-intro {{
      margin: 20px 0 0;
      font-size: 16px;
      line-height: 1.7;
      color: rgba(21, 20, 19, 0.9);
      max-width: 60ch;
    }}
    .inline-link {{
      text-decoration: underline;
      text-decoration-color: rgba(184, 67, 20, 0.45);
      text-underline-offset: 4px;
      font-weight: 600;
    }}
    .inline-link:hover {{ text-decoration-color: var(--vermilion); }}

    .cta-row {{
      margin-top: 26px;
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
    }}
    .btn-primary {{
      display: inline-flex; align-items: center; justify-content: center;
      padding: 12px 24px;
      background: var(--vermilion);
      color: var(--surface);
      font-size: 14px;
      font-weight: 600;
      text-decoration: none;
      border: 1px solid var(--vermilion);
      border-radius: var(--radius-btn);
      transition: background-color 180ms var(--ease-editorial), transform 180ms var(--ease-editorial);
    }}
    .btn-primary:hover {{ background: var(--vermilion-hover); border-color: var(--vermilion-hover); transform: translateY(-1px); }}
    .btn-secondary {{
      display: inline-flex; align-items: center; justify-content: center;
      padding: 12px 24px;
      background: var(--surface);
      color: var(--ink);
      font-size: 14px;
      font-weight: 600;
      text-decoration: none;
      border: 1px solid var(--hairline);
      border-radius: var(--radius-btn);
      transition: border-color 180ms var(--ease-editorial), transform 180ms var(--ease-editorial);
    }}
    .btn-secondary:hover {{ border-color: var(--ink); transform: translateY(-1px); }}

    .hero-badges {{
      margin-top: 28px;
      display: grid;
      grid-template-columns: 1fr;
      gap: 12px;
      max-width: 560px;
    }}
    @media (min-width: 560px) {{
      .hero-badges {{ grid-template-columns: 1fr 1fr; }}
    }}
    .page-badge {{
      display: block;
      text-decoration: none;
      padding: 14px 16px;
      background: var(--surface);
      border: 1px solid var(--hairline);
      border-radius: var(--radius-card);
      transition: border-color 180ms var(--ease-editorial), transform 220ms var(--ease-editorial);
    }}
    .page-badge:hover {{ border-color: var(--vermilion); transform: translateY(-2px); }}
    .page-badge-top {{
      display: flex; align-items: center; justify-content: space-between;
      font-family: var(--font-mono);
      font-size: 12px;
      font-weight: 600;
    }}
    .page-badge-arrow {{ color: var(--vermilion); font-size: 11px; }}
    .page-badge-sub {{ margin: 6px 0 0; font-size: 12.5px; color: var(--stone); line-height: 1.45; }}

    /* Single-Border Adaptive Dark-Mode Embed Stage (exact 4:5 Instagram media geometry = dead-center) */
    .dark-embed-stage {{
      position: relative;
      width: 100%;
      aspect-ratio: 4 / 4.92;
      min-height: 0;
      background: #0B0A09;
      overflow: hidden;
      isolation: isolate;
      border-bottom: 1px solid var(--cinema-border);
    }}
    .dark-embed-stage::after {{
      content: '';
      position: absolute;
      left: 0; right: 0; bottom: -1px;
      height: 3px;
      background: var(--cinema);
      pointer-events: none;
      z-index: 4;
    }}
    .dark-embed-stage--poster {{
      aspect-ratio: 1 / 1;
      min-height: 0;
    }}
    .dark-embed-iframe {{
      position: absolute;
      left: -1px;
      top: -55px;
      width: calc(100% + 2px);
      height: calc(100% + 180px);
      border: 0;
      display: block;
      background: #0B0A09;
      color-scheme: dark;
      opacity: 0;
      transition: opacity 420ms var(--ease-editorial);
    }}
    .dark-embed-stage.is-loaded .dark-embed-iframe,
    .modal-embed-stage.is-loaded .modal-embed-iframe {{
      opacity: 1;
    }}
    .dark-embed-mask-top {{
      position: absolute;
      left: 0; right: 0; top: 0;
      height: 4px;
      background: #0B0A09;
      pointer-events: none;
      z-index: 3;
    }}

    /* Featured Hero Stage (single outer border, flush media) */
    .hero-stage-wrap {{
      display: flex;
      justify-content: center;
    }}
    @media (min-width: 960px) {{
      .hero-stage-wrap {{ justify-content: flex-end; }}
    }}
    .hero-stage {{
      width: 100%;
      max-width: 356px;
      background: var(--cinema);
      color: var(--canvas);
      border: 1px solid var(--cinema-border);
      border-radius: var(--radius-card);
      overflow: hidden;
      box-shadow: 0 22px 44px -18px rgba(17, 16, 15, 0.35);
      cursor: pointer;
      transition: border-color 220ms var(--ease-editorial), transform 260ms var(--ease-editorial);
    }}
    .hero-stage:hover {{ border-color: var(--cinema-accent); }}
    .hero-stage .dark-embed-stage {{
      aspect-ratio: 4 / 4.92;
      min-height: 0;
    }}
    .hero-stage-head {{
      display: flex; justify-content: space-between; align-items: center;
      padding: 12px 16px;
      border-bottom: 1px solid var(--cinema-border);
      font-family: var(--font-mono);
      font-size: 10.5px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--cinema-muted);
    }}
    .hero-stage-foot {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 13px 16px;
    }}

    /* Section 2: Showcase */
    .section-head {{
      margin-bottom: 30px;
    }}
    .dual-context {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 16px;
      margin-bottom: 28px;
    }}
    @media (min-width: 768px) {{
      .dual-context {{ grid-template-columns: 1fr 1fr; }}
    }}
    .context-card {{
      padding: 20px 22px;
      background: var(--surface);
      border: 1px solid var(--hairline);
      border-radius: var(--radius-card);
    }}
    .context-card-top {{
      display: flex; align-items: center; justify-content: space-between; gap: 12px;
    }}
    .context-handle {{
      margin: 0;
      font-family: var(--font-mono);
      font-size: 13px;
      font-weight: 600;
    }}
    .context-link {{
      font-family: var(--font-mono);
      font-size: 11.5px;
      color: var(--vermilion);
      text-decoration: none;
    }}
    .context-link:hover {{ text-decoration: underline; }}
    .context-desc {{ margin: 10px 0 0; font-size: 14px; color: var(--stone); line-height: 1.55; }}
    .context-meta {{
      margin: 14px 0 0;
      padding-top: 10px;
      border-top: 1px solid var(--hairline);
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--ink);
    }}

    .filter-bar {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 28px;
    }}
    .filter-tab {{
      padding: 9px 16px;
      font-family: var(--font-mono);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      border: 1px solid var(--hairline);
      background: var(--surface);
      color: var(--stone);
      border-radius: var(--radius-btn);
      transition: background-color 180ms, color 180ms, border-color 180ms;
    }}
    .filter-tab:hover {{ border-color: var(--ink); color: var(--ink); }}
    .filter-tab.is-active {{
      background: var(--ink);
      color: var(--canvas);
      border-color: var(--ink);
    }}

    .showcase-grid {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 24px;
      align-items: start;
    }}
    @media (min-width: 720px) {{
      .showcase-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
    }}
    @media (min-width: 1060px) {{
      .showcase-grid {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
    }}
    .work-card {{
      background: var(--cinema);
      color: var(--canvas);
      border: 1px solid var(--cinema-border);
      border-radius: var(--radius-card);
      overflow: hidden;
      cursor: pointer;
      transition:
        opacity 760ms var(--ease-editorial),
        transform 760ms var(--ease-editorial),
        border-color 220ms var(--ease-editorial),
        box-shadow 260ms var(--ease-editorial);
    }}
    .work-card.is-filtered-out {{
      display: none !important;
    }}
    .work-card.is-revealed:hover {{
      border-color: var(--cinema-accent);
      box-shadow: 0 18px 36px -14px rgba(17, 16, 15, 0.45);
    }}
    .work-card:hover .expand-icon {{
      color: var(--canvas);
      border-color: var(--cinema-accent);
      background: rgba(224, 122, 79, 0.14);
    }}
    .card-body {{
      padding: 18px 18px 18px;
      background: var(--cinema);
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}
    .card-meta-row {{
      display: flex; align-items: center; justify-content: space-between; gap: 8px;
      font-family: var(--font-mono);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.06em;
    }}
    .card-handle {{ color: var(--cinema-accent); }}
    .card-format {{ color: var(--cinema-muted); }}
    .card-title {{
      margin: 0;
      font-family: var(--font-display);
      font-size: 20px;
      font-weight: 700;
      letter-spacing: -0.022em;
      color: var(--canvas);
      line-height: 1.22;
    }}
    .card-hindi {{ margin: 4px 0 0; font-size: 13px; color: var(--cinema-muted); }}
    .card-note {{
      margin: 0;
      font-size: 13.5px;
      line-height: 1.58;
      color: var(--cinema-soft);
    }}
    .card-tags {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }}
    .card-tag {{
      padding: 4px 9px;
      font-family: var(--font-mono);
      font-size: 10.5px;
      background: var(--cinema-surface);
      color: var(--cinema-soft);
      border: 1px solid var(--cinema-border);
      border-radius: var(--radius-chip);
    }}
    .card-tools {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }}
    .card-tool {{
      padding: 3px 8px;
      font-family: var(--font-mono);
      font-size: 10px;
      color: var(--cinema-muted);
      background: #0F0E0D;
      border: 1px solid #24211E;
      border-radius: var(--radius-chip);
    }}
    .card-bottom-row {{
      margin-top: 4px;
      padding-top: 12px;
      border-top: 1px solid var(--cinema-border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }}
    .expand-icon {{
      width: 28px;
      height: 28px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      border-radius: var(--radius-chip);
      border: 1px solid var(--cinema-border);
      color: var(--cinema-muted);
      transition: color 180ms, border-color 180ms, background-color 180ms;
    }}
    .card-ig-link {{
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--cinema-accent);
      text-decoration: none;
    }}
    .card-ig-link:hover {{ text-decoration: underline; }}

    /* Section 3: Role Fit Matrix */
    .role-grid {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 24px;
      margin-top: 34px;
    }}
    @media (min-width: 960px) {{
      .role-grid {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
    }}
    .role-card {{
      background: var(--surface);
      border: 1px solid var(--hairline);
      border-radius: var(--radius-card);
      padding: 26px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .role-card-head {{
      display: flex; align-items: center; justify-content: space-between;
      padding-bottom: 12px;
      margin-bottom: 18px;
      border-bottom: 1px solid var(--hairline);
    }}
    .role-req {{
      font-family: var(--font-mono);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--vermilion);
      font-weight: 600;
    }}
    .role-num {{ font-family: var(--font-display); font-size: 18px; font-weight: 700; color: var(--stone); }}
    .role-body {{ margin: 12px 0 0; font-size: 14.5px; color: var(--stone); line-height: 1.65; }}
    .role-proof {{
      margin: 22px 0 0;
      padding-top: 14px;
      border-top: 1px solid var(--hairline);
      font-family: var(--font-mono);
      font-size: 11.5px;
      color: var(--ink);
      line-height: 1.55;
    }}

    /* Section 4: AI Pipeline */
    .pipeline-tabs {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
      margin: 30px 0 20px;
    }}
    @media (min-width: 900px) {{
      .pipeline-tabs {{ grid-template-columns: repeat(4, minmax(0, 1fr)); }}
    }}
    .pipeline-tab {{
      padding: 16px;
      text-align: left;
      background: var(--surface);
      color: var(--ink);
      border: 1px solid var(--hairline);
      border-radius: var(--radius-btn);
      transition: background-color 180ms, color 180ms, border-color 180ms;
    }}
    .pipeline-tab:hover {{ border-color: var(--ink); }}
    .pipeline-tab.is-active {{
      background: var(--ink);
      color: var(--canvas);
      border-color: var(--ink);
    }}
    .pipeline-tab-num {{
      display: block;
      font-family: var(--font-mono);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--vermilion);
    }}
    .pipeline-tab.is-active .pipeline-tab-num {{ color: var(--cinema-accent); }}
    .pipeline-tab-title {{ display: block; font-size: 14px; font-weight: 600; margin-top: 5px; line-height: 1.35; }}

    .pipeline-panel {{
      background: var(--surface);
      border: 1px solid var(--hairline);
      border-radius: var(--radius-card);
      padding: 26px;
      display: grid;
      grid-template-columns: 1fr;
      gap: 28px;
    }}
    @media (min-width: 900px) {{
      .pipeline-panel {{
        padding: 36px;
        grid-template-columns: minmax(0, 7fr) minmax(0, 5fr);
        gap: 36px;
      }}
    }}
    .pipeline-side {{
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 24px;
    }}
    @media (min-width: 900px) {{
      .pipeline-side {{
        border-left: 1px solid var(--hairline);
        padding-left: 32px;
      }}
    }}
    .pipeline-list {{ margin: 18px 0 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 12px; }}
    .pipeline-list li {{ display: flex; align-items: flex-start; gap: 12px; font-size: 14.5px; color: var(--stone); line-height: 1.62; }}
    .pipeline-bar-marker {{ width: 10px; height: 2px; background: var(--vermilion); margin-top: 11px; flex-shrink: 0; border-radius: 2px; }}
    .tool-chips {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }}
    .tool-chip {{
      padding: 6px 12px;
      font-family: var(--font-mono);
      font-size: 11.5px;
      background: var(--canvas);
      color: var(--ink);
      border: 1px solid var(--hairline);
      border-radius: var(--radius-chip);
    }}
    .check-box {{
      padding: 16px;
      background: var(--canvas);
      border: 1px solid var(--hairline);
      border-radius: var(--radius-btn);
    }}

    /* Section 5: Commitment Letter */
    .letter-wrap {{ max-width: 65ch; margin: 0 auto; }}
    .letter-body {{ margin-top: 28px; display: flex; flex-direction: column; gap: 18px; font-size: 16.5px; line-height: 1.78; color: rgba(21,20,19,0.9); }}
    .letter-body p {{ margin: 0; }}
    .letter-signoff {{
      margin-top: 36px;
      padding-top: 22px;
      border-top: 1px solid var(--hairline);
      display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 10px;
    }}

    /* Section 6: Footer */
    .site-footer {{ padding: 56px 0 72px; }}
    .footer-card {{
      background: var(--surface);
      border: 1px solid var(--hairline);
      border-radius: var(--radius-card);
      padding: 28px;
    }}
    @media (min-width: 768px) {{ .footer-card {{ padding: 40px; }} }}
    .footer-top {{
      display: flex; flex-direction: column; gap: 24px;
      padding-bottom: 28px;
      border-bottom: 1px solid var(--hairline);
    }}
    @media (min-width: 900px) {{
      .footer-top {{ flex-direction: row; align-items: center; justify-content: space-between; }}
    }}
    .footer-actions {{ display: flex; flex-wrap: wrap; gap: 10px; }}
    .btn-dark {{
      display: inline-flex; align-items: center; justify-content: center;
      padding: 11px 18px;
      background: var(--ink);
      color: var(--canvas);
      border: 1px solid var(--ink);
      border-radius: var(--radius-btn);
      font-family: var(--font-mono);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      text-decoration: none;
      transition: background-color 180ms, border-color 180ms;
    }}
    .btn-dark:hover {{ background: var(--vermilion); border-color: var(--vermilion); }}
    .btn-outline-mono {{
      display: inline-flex; align-items: center; justify-content: center;
      padding: 11px 18px;
      background: var(--surface);
      color: var(--ink);
      border: 1px solid var(--hairline);
      border-radius: var(--radius-btn);
      font-family: var(--font-mono);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      text-decoration: none;
    }}
    .btn-outline-mono:hover {{ border-color: var(--ink); }}
    .footer-grid {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 24px;
      padding-top: 28px;
      font-size: 14px;
    }}
    @media (min-width: 640px) {{ .footer-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
    @media (min-width: 960px) {{ .footer-grid {{ grid-template-columns: repeat(4, minmax(0, 1fr)); }} }}
    .footer-label {{
      margin: 0;
      font-family: var(--font-mono);
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--stone);
    }}

    /* Dark-Room Screening Modal (#11100F) — Single Seamless Outer Border (Flush Media) */
    .modal-backdrop {{
      display: none;
      position: fixed;
      inset: 0;
      z-index: 80;
      background: rgba(11, 10, 9, 0.94);
      backdrop-filter: blur(6px);
      padding: 16px;
      align-items: center;
      justify-content: center;
      overflow-y: auto;
    }}
    .modal-backdrop.is-open {{ display: flex; }}
    @keyframes modalRise {{
      from {{ opacity: 0; transform: translate3d(0, 16px, 0) scale(0.975); }}
      to {{ opacity: 1; transform: translate3d(0, 0, 0) scale(1); }}
    }}
    .modal-dialog {{
      width: 100%;
      max-width: 920px;
      background: var(--cinema);
      color: var(--canvas);
      border: 1px solid var(--cinema-border);
      border-radius: var(--radius-card);
      overflow: hidden;
      box-shadow: 0 28px 64px rgba(0, 0, 0, 0.65);
      margin: auto;
      animation: modalRise 320ms var(--ease-editorial) both;
    }}
    .modal-topbar {{
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px;
      padding: 12px 18px;
      border-bottom: 1px solid var(--cinema-border);
    }}
    .modal-controls {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
    .modal-icon-btn {{
      width: 34px;
      height: 34px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: transparent;
      color: #D6D3D1;
      border: 1px solid var(--cinema-border);
      border-radius: var(--radius-btn);
      font-family: var(--font-mono);
      font-size: 14px;
      transition: border-color 180ms, color 180ms, background-color 180ms;
    }}
    .modal-icon-btn:hover {{ border-color: var(--canvas); color: var(--canvas); background: rgba(255,255,255,0.06); }}
    .modal-close {{
      width: 34px;
      height: 34px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: var(--canvas);
      color: var(--cinema);
      border: 1px solid var(--canvas);
      border-radius: var(--radius-btn);
      font-family: var(--font-mono);
      font-size: 14px;
      transition: background-color 180ms, border-color 180ms, color 180ms;
    }}
    .modal-close:hover {{ background: var(--vermilion); border-color: var(--vermilion); color: var(--surface); }}

    .modal-split {{
      display: grid;
      grid-template-columns: 1fr;
    }}
    @media (min-width: 820px) {{
      .modal-split {{
        grid-template-columns: minmax(0, 7fr) minmax(0, 5fr);
      }}
    }}
    .modal-body-dark {{
      background: #0B0A09;
      padding: 0;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .modal-embed-stage {{
      position: relative;
      height: min(70vh, 540px);
      aspect-ratio: 4 / 4.92;
      width: auto;
      max-width: 100%;
      background: #0B0A09;
      overflow: hidden;
      isolation: isolate;
    }}
    .modal-embed-stage--poster {{
      height: min(64vh, 460px);
      aspect-ratio: 1 / 1;
      width: auto;
      max-width: 100%;
    }}
    .modal-embed-iframe {{
      position: absolute;
      left: -1px;
      top: -55px;
      width: calc(100% + 2px);
      height: calc(100% + 180px);
      border: 0;
      display: block;
      background: #0B0A09;
      color-scheme: dark;
      opacity: 0;
      transition: opacity 420ms var(--ease-editorial);
    }}
    .modal-details-panel {{
      padding: 26px 24px;
      background: var(--cinema);
      border-top: 1px solid var(--cinema-border);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 20px;
    }}
    @media (min-width: 820px) {{
      .modal-details-panel {{
        border-top: 0;
        border-left: 1px solid var(--cinema-border);
      }}
    }}
    .modal-detail-label {{
      margin: 0 0 8px;
      font-family: var(--font-mono);
      font-size: 10.5px;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--cinema-accent);
    }}

    @media (prefers-reduced-motion: reduce) {{
      html {{ scroll-behavior: auto !important; }}
      [data-reveal], [data-reveal="scale"], [data-reveal="left"], .work-card .card-detail-step {{
        opacity: 1 !important;
        transform: none !important;
        transition: none !important;
      }}
      .embed-skeleton {{ animation: none !important; }}
      *, *::before, *::after {{
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
      }}
    }}
  </style>
</head>
<body>
  <div aria-hidden="true" class="progress-track"><div id="scroll-progress" class="progress-bar"></div></div>

  <header class="site-header">
    <div class="container header-inner">
      <a href="#top" class="brand">
        <span class="brand-name">Gaurav</span>
        <span class="brand-sub">Gita Participant</span>
      </a>

      <nav aria-label="Primary Navigation" class="nav-desktop">
        <a href="#work">Live Work</a>
        <a href="#role-fit">Role Fit</a>
        <a href="#pipeline">AI Pipeline</a>
        <a href="#commitment">Commitment</a>
        <a href="#contact" class="nav-cta">Contact</a>
      </nav>

      <button id="mobile-menu-btn" type="button" class="mobile-toggle" aria-label="Open navigation menu" aria-expanded="false">≡</button>
    </div>

    <nav id="mobile-menu" aria-label="Mobile Navigation" class="mobile-drawer">
      <a href="#work" class="mobile-nav-link">Live Work</a>
      <a href="#role-fit" class="mobile-nav-link">Role Fit</a>
      <a href="#pipeline" class="mobile-nav-link">AI Pipeline</a>
      <a href="#commitment" class="mobile-nav-link">Commitment</a>
      <a href="#contact" class="mobile-nav-link nav-cta">Contact</a>
    </nav>
  </header>

  <main id="top">
    <!-- EDITORIAL HERO -->
    <section class="section">
      <div class="container hero-grid">
        <div>
          <p class="eyebrow" data-reveal style="--reveal-delay: 40ms;">7-Day Social Media Bootcamp — Gita Participant</p>
          <h1 class="display-h1" data-reveal style="--reveal-delay: 110ms;">Stopping the endless loop of “just one more reels.”</h1>
          <p class="hero-quote" data-reveal="left" style="--reveal-delay: 190ms;">
            “शर्तें कभी पूरी नहीं होतीं, क्योंकि शर्त रखने वाला नहीं बदलता।” — A single sharp reel or poster can interrupt the scroll long enough for genuine self-observation.
          </p>
          <p class="hero-intro" data-reveal style="--reveal-delay: 260ms;">
            I am <strong>Gaurav</strong>, a Gita Samagam participant actively running
            <a href="https://www.instagram.com/truthwarrior999/" target="_blank" rel="noopener noreferrer" class="inline-link">@truthwarrior999</a>
            and
            <a href="https://www.instagram.com/solvermindset/" target="_blank" rel="noopener noreferrer" class="inline-link">@solvermindset</a>,
            combining video editing, graphic design, and AI workflows (Claude, ChatGPT, Grok, Gemini) to turn clarity into scroll-stopping social media content.
          </p>

          <div class="cta-row" data-reveal style="--reveal-delay: 320ms;">
            <a href="#work" class="btn-primary">Explore Live Work</a>
            <a href="#commitment" class="btn-secondary">Why This Bootcamp</a>
          </div>

          <div class="hero-badges">
            <a href="https://www.instagram.com/solvermindset/" target="_blank" rel="noopener noreferrer" class="page-badge" data-reveal style="--reveal-delay: 380ms;">
              <div class="page-badge-top"><span>@solvermindset</span><span class="page-badge-arrow">Instagram ↗</span></div>
              <p class="page-badge-sub">Gaurav | Acharya Prashant Gita — 2.5L views in 30 days</p>
            </a>
            <a href="https://www.instagram.com/truthwarrior999/" target="_blank" rel="noopener noreferrer" class="page-badge" data-reveal style="--reveal-delay: 450ms;">
              <div class="page-badge-top"><span>@truthwarrior999</span><span class="page-badge-arrow">Instagram ↗</span></div>
              <p class="page-badge-sub">Acharya Prashant Editorial Reels &amp; Posters</p>
            </a>
          </div>
        </div>

        <div class="hero-stage-wrap">
          <div id="hero-featured-stage" class="hero-stage" role="button" tabindex="0" aria-label="Featured Reel" data-reveal="scale" style="--reveal-delay: 220ms;"></div>
        </div>
      </div>
    </section>

    <!-- LIVE WORK SHOWCASE -->
    <section id="work" class="section">
      <div class="container">
        <div class="section-head" data-reveal>
          <p class="eyebrow">Live Work Archive</p>
          <h2 class="display-h2">Reels &amp; Posters from Both Pages</h2>
        </div>

        <div class="dual-context">
          <div class="context-card" data-reveal style="--reveal-delay: 60ms;">
            <div class="context-card-top">
              <h3 class="context-handle">@solvermindset</h3>
              <a href="https://www.instagram.com/solvermindset/" target="_blank" rel="noopener noreferrer" class="context-link">Open Profile ↗</a>
            </div>
            <p class="context-desc">Gita-rooted reels and editorial quote carousels dissecting everyday mental traps — fear, motivation, disruption, and hidden prices.</p>
            <p class="context-meta">2.5L views in 30 days across 10 posts — Top themes: Disruption (63.8K), Motivation (27.1K), Fear (17.1K), Hidden Price (12.3K)</p>
          </div>

          <div class="context-card" data-reveal style="--reveal-delay: 140ms;">
            <div class="context-card-top">
              <h3 class="context-handle">@truthwarrior999</h3>
              <a href="https://www.instagram.com/truthwarrior999/" target="_blank" rel="noopener noreferrer" class="context-link">Open Profile ↗</a>
            </div>
            <p class="context-desc">Sharp Acharya Prashant editorial reels — direct hook framing, crisp Hindi/English subtitles, and unadorned clarity.</p>
            <p class="context-meta">Focus: Scroll-stopping self-inquiry for young viewers caught in distraction and social conditioning.</p>
          </div>
        </div>

        <div id="filter-bar" role="tablist" aria-label="Filter showcase by page or format" class="filter-bar" data-reveal style="--reveal-delay: 100ms;"></div>
        <div id="showcase-grid" class="showcase-grid"></div>
      </div>
    </section>

    <!-- BUILT FOR THE ROLE MATRIX -->
    <section id="role-fit" class="section">
      <div class="container">
        <div style="max-width: 640px;" data-reveal>
          <p class="eyebrow">Role Alignment</p>
          <h2 class="display-h2">Ready to Learn and Grow with the Foundation’s Standards</h2>
        </div>

        <div class="role-grid">
          <div class="role-card" data-reveal style="--reveal-delay: 60ms;">
            <div>
              <div class="role-card-head">
                <span class="role-req">AI-Powered Content Production</span>
                <span class="role-num">01</span>
              </div>
              <h3 class="display-h3">Human editorial judgment, accelerated by AI craft.</h3>
              <p class="role-body">Running @truthwarrior999 and @solvermindset requires turning raw talks and sharp ideas into finished 9:16 reels and 4:5 posters consistently. I pair Claude, ChatGPT, Grok, Gemini, Nano Banana 3, FFmpeg, and code-assisted motion workflows to move from concept to polished visual faster — without letting the output look synthetic or hollow.</p>
            </div>
            <p class="role-proof">Recent reach on @solvermindset: 2.5L views across 10 posts in 30 days (Disruption 63.8K, Motivation 27.1K).</p>
          </div>

          <div class="role-card" data-reveal style="--reveal-delay: 140ms;">
            <div>
              <div class="role-card-head">
                <span class="role-req">Trend Research &amp; Reframing</span>
                <span class="role-num">02</span>
              </div>
              <h3 class="display-h3">Trend-to-Truth Research System — never mindless trend-chasing.</h3>
              <p class="role-body">Most social media accounts copy a viral format and lose their message. My research workflow studies why a hook holds attention in the first three seconds, identifies the everyday restlessness behind a cultural trend, and reframes it into an honest self-inquiry prompt aligned with Acharya Prashant’s teachings.</p>
            </div>
            <p class="role-proof">Focuses on scroll-stopping mirror questions around fear, borrowed motivation, postponed living, and hidden emotional costs.</p>
          </div>

          <div class="role-card" data-reveal style="--reveal-delay: 220ms;">
            <div>
              <div class="role-card-head">
                <span class="role-req">Deadline Discipline &amp; Quality</span>
                <span class="role-num">03</span>
              </div>
              <h3 class="display-h3">Steady workflow, clean files, and open to every revision.</h3>
              <p class="role-body">Managing two active Instagram pages alongside B.Com studies and Gita sessions demanded a repeatable batch pipeline — scripted hooks, reusable typography systems, and strict pre-publish checklists. I treat deadlines as non-negotiable and welcome direct editorial feedback to raise the bar every cycle.</p>
            </div>
            <p class="role-proof">Mobile readability checks on every cut, clean source handoffs, and full availability for all 7 days of the Bootcamp.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- AI-TO-REEL & POSTER PIPELINE -->
    <section id="pipeline" class="section">
      <div class="container">
        <div style="max-width: 640px;" data-reveal>
          <p class="eyebrow">Production Workflow</p>
          <h2 class="display-h2">Inside My AI-to-Reel &amp; Poster Pipeline</h2>
        </div>

        <div id="pipeline-tabs" role="tablist" aria-label="Production Pipeline Stages" class="pipeline-tabs" data-reveal style="--reveal-delay: 80ms;"></div>
        <div id="pipeline-panel" role="tabpanel" aria-live="polite" class="pipeline-panel" data-reveal="scale" style="--reveal-delay: 140ms;"></div>
      </div>
    </section>

    <!-- COMMITMENT LETTER -->
    <section id="commitment" class="section">
      <div class="container">
        <div class="letter-wrap">
          <p class="eyebrow" data-reveal>Commitment Letter</p>
          <h2 class="display-h2" data-reveal style="--reveal-delay: 70ms;">Why I Want to Be in This 7-Day Bootcamp</h2>

          <div class="letter-body">
            <p data-reveal style="--reveal-delay: 120ms;">
              Attending Acharya Prashant’s Gita sessions changed how I look at my own excuses. Before that, it was easy to hide behind the next milestone — the next exam, the next skill, the next convenient month. Seeing that the condition-setter itself never changes made one thing plain: if clarity matters, it has to show up in what I build and commit to right now.
            </p>
            <p data-reveal style="--reveal-delay: 180ms;">
              That is why I started editing reels and designing posters on <strong>@truthwarrior999</strong> and <strong>@solvermindset</strong> — not to collect vanity numbers, but to test whether short-form media can serve truth instead of feeding distraction. A well-placed 30-second video cannot replace deep study, yet it can stop someone mid-scroll and point them toward
              <a href="https://acharyaprashant.org/" target="_blank" rel="noopener noreferrer" class="inline-link">acharyaprashant.org</a>
              and their own honest inquiry.
            </p>
            <p data-reveal style="--reveal-delay: 240ms;">
              I am not applying to the <strong>7-Day Free Online Social Media Bootcamp</strong> to pretend I already know everything. I am eager to join specifically to learn how the Foundation thinks about editorial precision, AI production standards, and team feedback — and to shed whatever habits in my current editing still get in the way of clarity.
            </p>
            <p data-reveal style="--reveal-delay: 300ms;">
              For all seven days, I commit to full attendance, punctual project submissions, and direct accountability. If selected to contribute to PrashantAdvait Foundation’s social media team afterward, I am ready to put my full effort, technical discipline, and daily consistency behind the Gita Mission.
            </p>
          </div>

          <div class="letter-signoff" data-reveal style="--reveal-delay: 340ms;">
            <div>
              <p class="display-h3" style="font-size: 24px;">Gaurav</p>
              <p style="margin: 4px 0 0; font-family: var(--font-mono); font-size: 11.5px; color: var(--stone);">Gita Participant — B.Com, Pandit Ravishankar Shukla University (PRSU), Raipur</p>
            </div>
            <p style="margin: 0; font-family: var(--font-mono); font-size: 11.5px; color: var(--stone);">Raipur, Chhattisgarh, India</p>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- CONTACT FOOTER -->
  <footer id="contact" class="site-footer">
    <div class="container">
      <div class="footer-card" data-reveal="scale">
        <div class="footer-top">
          <div>
            <p class="eyebrow">Contact</p>
            <h2 class="display-h2" style="font-size: clamp(26px, 3.4vw, 36px);">Get in Touch</h2>
            <p style="margin: 8px 0 0; font-size: 14px; color: var(--stone);">Raipur, Chhattisgarh, India — Remote-ready, full attendance for all 7 days, adaptable as required</p>
          </div>

          <div class="footer-actions">
            <a href="tel:+918818818806" class="btn-dark">Call 8818818806</a>
            <a href="mailto:vermajigaurav6@gmail.com?subject=PAF%207-Day%20Social%20Media%20Bootcamp%20%E2%80%94%20Gaurav" class="btn-outline-mono">Email Gaurav</a>
          </div>
        </div>

        <div class="footer-grid">
          <div data-reveal style="--reveal-delay: 60ms;">
            <p class="footer-label">Phone / WhatsApp</p>
            <a href="tel:+918818818806" style="display:block; margin-top:6px; font-weight:600; text-decoration:none;">+91 88188 18806</a>
            <a href="https://wa.me/918818818806" target="_blank" rel="noopener noreferrer" style="display:inline-block; margin-top:3px; font-family:var(--font-mono); font-size:11.5px; color:var(--vermilion); text-decoration:none;">WhatsApp ↗</a>
          </div>
          <div data-reveal style="--reveal-delay: 120ms;">
            <p class="footer-label">Email</p>
            <a href="mailto:vermajigaurav6@gmail.com" style="display:block; margin-top:6px; font-weight:600; text-decoration:none; word-break:break-all;">vermajigaurav6@gmail.com</a>
          </div>
          <div data-reveal style="--reveal-delay: 180ms;">
            <p class="footer-label">Instagram Pages</p>
            <div style="margin-top:6px; display:flex; flex-direction:column; gap:4px;">
              <a href="https://www.instagram.com/truthwarrior999/" target="_blank" rel="noopener noreferrer" style="font-weight:600; text-decoration:none;">@truthwarrior999 ↗</a>
              <a href="https://www.instagram.com/solvermindset/" target="_blank" rel="noopener noreferrer" style="font-weight:600; text-decoration:none;">@solvermindset ↗</a>
            </div>
          </div>
          <div data-reveal style="--reveal-delay: 240ms;">
            <p class="footer-label">Languages &amp; Base</p>
            <p style="margin:6px 0 0; font-weight:600;">Hindi (Native), English (Fluent)</p>
            <p style="margin:2px 0 0; font-size:12px; color:var(--stone);">Raipur, Chhattisgarh, India</p>
          </div>
        </div>
      </div>
    </div>
  </footer>

  <!-- DARK-ROOM EMBEDDED SCREENING MODAL (#11100F) -->
  <div id="screening-modal" role="dialog" aria-modal="true" aria-label="Instagram Screening Box" class="modal-backdrop">
    <div id="modal-card" class="modal-dialog"></div>
  </div>

  <script>
    const PROFILE = {profile_json};
    const DATASET = {dataset_json};

    const FILTERS = [
      ['all', 'All Work'],
      ['truthwarrior999', '@truthwarrior999'],
      ['solvermindset', '@solvermindset'],
      ['posters', 'Posters & Graphics'],
    ];

    const PIPELINE_STAGES = [
      {{
        id: 'observation',
        number: '01',
        title: 'Observation & Trend Mining',
        summary: 'Every piece begins with real human friction — the recurring “just let this exam, promotion, or weekend pass” loop — paired with daily study of short-form retention patterns.',
        details: [
          'Track what young audiences actually pause for across Instagram Reels, Shorts, and Gita community discussions without chasing shallow viral gimmicks.',
          'Separate genuine psychological blind spots (fear, borrowed motivation, postponed living) from noisy internet outrage.',
          'Pair one sharp everyday question with an exact Acharya Prashant clip or Advaita Vedanta contrast before opening any editor.'
        ],
        tools: ['Instagram Insights', 'Audience Comment Mining', 'Gita Session Notes'],
        checkLabel: 'Filter Question',
        checkValue: 'Does this interrupt conditioning — or merely entertain it?'
      }},
      {{
        id: 'ideation',
        number: '02',
        title: 'AI Ideation & Script Tightening',
        summary: 'Use Claude, ChatGPT, Grok, and Gemini as structured sparring partners to stress-test 3-second opening hooks, tighten Hindi/English phrasing, and strip out filler.',
        details: [
          'Draft 5–8 hook variations and ruthlessly cut any line that sounds like motivational fluff or clickbait exaggeration.',
          'Check Hindi and English subtitle phrasing side-by-side so philosophical precision stays intact when read on a muted phone screen.',
          'Map visual beats to exact timestamps so the first 3 seconds establish tension and clarity immediately.'
        ],
        tools: ['Claude', 'ChatGPT', 'Grok', 'Gemini'],
        checkLabel: 'Tone Audit',
        checkValue: 'Clarity over comfort. Mirror over motivation. Zero distortion of the teaching.'
      }},
      {{
        id: 'craft',
        number: '03',
        title: 'Video Editing & Poster Craft',
        summary: 'Assemble tight retention cuts, custom AI opening visuals, clean Devanagari/Latin typography, and balanced voice-first audio using modern editing and programmatic pipelines.',
        details: [
          'Cut dead breaths and pacing drags cleanly while preserving the natural weight and silence of Acharya Prashant’s voice.',
          'Generate crisp, style-consistent visual frames and editorial posters using AI image pipelines (Nano Banana 3) and disciplined grid typography.',
          'Use FFmpeg and code-assisted motion graphics for repeatable subtitle timing, aspect-ratio precision (9:16 & 4:5), and clean exports.'
        ],
        tools: ['Nano Banana 3', 'FFmpeg', 'Code-Assisted Motion', 'Editorial Typography'],
        checkLabel: 'Visual Standard',
        checkValue: 'No visual clutter, no cropped headlines, readable at arm’s length on a 390px screen.'
      }},
      {{
        id: 'qa',
        number: '04',
        title: 'Quality Check & On-Time Delivery',
        summary: 'Review every frame on mobile before publishing — verifying legibility, audio loudness, philosophical faithfulness, and punctual delivery.',
        details: [
          'Verify safe-zone margins so Instagram’s UI buttons and caption overlay never obscure subtitles or poster focal points.',
          'Normalize voice clarity against subtle background beds so speech remains effortless to hear on phone speakers.',
          'Batch assets cleanly with organized source files so revisions requested by Foundation editors can be turned around quickly.'
        ],
        tools: ['Mobile Safe-Zone Check', 'Loudness Normalization', 'Structured Asset Archive'],
        checkLabel: 'Delivery Discipline',
        checkValue: 'Ready before deadline, open to direct editorial critique, zero excuses.'
      }}
    ];

    let activeFilter = 'all';
    let activePipelineIdx = 0;
    let selectedPostId = null;
    let lastTriggerEl = null;

    /* =====================================================================
       SINGLE-ACTIVE-VIDEO AUTO-PAUSE CONTROLLER
       ===================================================================== */
    let activeEmbedIframe = null;

    function getStageEl(iframe) {{
      return iframe ? iframe.closest('.dark-embed-stage, .modal-embed-stage') : null;
    }}

    function pauseActiveEmbed(exceptIframe) {{
      if (!activeEmbedIframe || activeEmbedIframe === exceptIframe) return;
      const prev = activeEmbedIframe;
      const prevStage = getStageEl(prev);
      if (prevStage) prevStage.classList.remove('is-playing');
      activeEmbedIframe = null;
      if (document.body.contains(prev)) {{
        const src = prev.getAttribute('src');
        if (src) {{
          prev.setAttribute('src', src);
        }}
      }}
    }}

    function markEmbedActive(iframe) {{
      if (!iframe || iframe.tagName !== 'IFRAME') return;
      if (activeEmbedIframe && activeEmbedIframe !== iframe) {{
        pauseActiveEmbed(iframe);
      }}
      activeEmbedIframe = iframe;
      const stage = getStageEl(iframe);
      if (stage) stage.classList.add('is-playing');
    }}

    window.addEventListener('blur', () => {{
      setTimeout(() => {{
        const el = document.activeElement;
        if (el && el.tagName === 'IFRAME' && el.hasAttribute('data-embed-video')) {{
          markEmbedActive(el);
        }}
      }}, 0);
    }});

    document.addEventListener('pointerdown', (e) => {{
      if (!activeEmbedIframe) return;
      const activeStage = getStageEl(activeEmbedIframe);
      if (activeStage && activeStage.contains(e.target)) return;
      pauseActiveEmbed(null);
    }}, true);

    /* Skeleton loader hook: reveal each reel immediately when it finishes loading */
    function bindEmbedSkeleton(stageEl, onDone) {{
      if (!stageEl) return;
      const iframe = stageEl.querySelector('iframe');
      if (!iframe) return;
      let settled = false;
      const finish = () => {{
        if (settled) return;
        settled = true;
        stageEl.classList.add('is-loaded');
        if (typeof onDone === 'function') onDone();
      }};
      iframe.addEventListener('load', () => {{
        setTimeout(finish, 180);
      }}, {{ once: true }});
      // Safety fallback so a slow/blocked embed never stalls the queue
      setTimeout(finish, 2600);
    }}

    /* =====================================================================
       PROGRESSIVE PRIORITY EMBED QUEUE
       - Loads Hero Featured Reel first at full bandwidth
       - Then loads Grid Reel #1 solo so it appears fastest
       - Then loads remaining reels across ALL tabs in background (2 at a time)
       - Reveals each reel individually the instant it loads
       - Switching tabs reprioritizes unloaded visible reels without reloading loaded ones
       ===================================================================== */
    const embedQueue = [];
    let activeLoads = 0;
    let gridCompletedCount = 0;
    let queueStarted = false;

    function isCardVisibleForFilter(card, filterKey) {{
      if (filterKey === 'all') return true;
      if (filterKey === 'posters') {{
        const mt = card.dataset.mediaType;
        return mt === 'poster' || mt === 'carousel';
      }}
      return card.dataset.handle === filterKey;
    }}

    function pumpEmbedQueue() {{
      if (!queueStarted) return;
      const maxConcurrent = gridCompletedCount === 0 ? 1 : 2;
      while (activeLoads < maxConcurrent && embedQueue.length > 0) {{
        const job = embedQueue.shift();
        if (!job || job.started) continue;
        job.started = true;
        activeLoads++;
        const {{ stageEl, iframe, embedUrl }} = job;
        bindEmbedSkeleton(stageEl, () => {{
          activeLoads = Math.max(0, activeLoads - 1);
          gridCompletedCount++;
          pumpEmbedQueue();
        }});
        iframe.setAttribute('src', embedUrl);
      }}
    }}

    function reprioritizeEmbedQueue() {{
      if (embedQueue.length <= 1) return;
      embedQueue.sort((a, b) => {{
        const aVis = isCardVisibleForFilter(a.card, activeFilter) ? 0 : 1;
        const bVis = isCardVisibleForFilter(b.card, activeFilter) ? 0 : 1;
        if (aVis !== bVis) return aVis - bVis;
        return a.order - b.order;
      }});
      pumpEmbedQueue();
    }}

    function startGridQueueOnce() {{
      if (queueStarted) return;
      queueStarted = true;
      reprioritizeEmbedQueue();
      pumpEmbedQueue();
    }}

    function skeletonMarkup() {{
      return `
        <div class="embed-skeleton" aria-hidden="true">
          <div class="embed-skeleton-ring"><div class="embed-skeleton-tri"></div></div>
          <div class="embed-skeleton-bars">
            <div class="embed-skeleton-bar"></div>
            <div class="embed-skeleton-bar embed-skeleton-bar--short"></div>
          </div>
        </div>
      `;
    }}

    function expandIconSvg() {{
      return `<svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="10 2 14 2 14 6"/><polyline points="6 14 2 14 2 10"/><line x1="14" y1="2" x2="9.5" y2="6.5"/><line x1="2" y1="14" x2="6.5" y2="9.5"/></svg>`;
    }}

    function esc(str) {{
      return String(str || '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }}

    let revealObserver = null;
    function setupRevealObserver() {{
      const reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (reduced || typeof IntersectionObserver === 'undefined') {{
        document.querySelectorAll('[data-reveal]').forEach(el => el.classList.add('is-revealed'));
        return;
      }}
      if (!revealObserver) {{
        revealObserver = new IntersectionObserver((entries) => {{
          entries.forEach(entry => {{
            if (entry.isIntersecting) {{
              entry.target.classList.add('is-revealed');
              revealObserver.unobserve(entry.target);
            }}
          }});
        }}, {{
          threshold: 0.1,
          rootMargin: '0px 0px -36px 0px'
        }});
      }}
      document.querySelectorAll('[data-reveal]:not(.is-revealed)').forEach(el => {{
        revealObserver.observe(el);
      }});
    }}

    function getFilteredPosts() {{
      const posts = DATASET.posts;
      if (activeFilter === 'truthwarrior999') return posts.filter(p => p.handle === 'truthwarrior999');
      if (activeFilter === 'solvermindset') return posts.filter(p => p.handle === 'solvermindset');
      if (activeFilter === 'posters') return posts.filter(p => p.mediaType === 'poster' || p.mediaType === 'carousel');
      return posts;
    }}

    function renderHeroFeatured() {{
      const featured = DATASET.posts.find(p => p.featured) || DATASET.posts[0];
      const container = document.getElementById('hero-featured-stage');
      container.innerHTML = `
        <div class="hero-stage-head">
          <span>Featured Reel</span>
          <span style="color:var(--cinema-accent);">@${{esc(featured.handle)}}</span>
        </div>
        <div class="dark-embed-stage">
          ${{skeletonMarkup()}}
          <div class="dark-embed-mask-top"></div>
          <iframe
            src="${{esc(featured.embedUrl)}}"
            title="${{esc(featured.title)}} — Instagram Live Embed"
            class="dark-embed-iframe"
            data-embed-video="hero"
            allow="autoplay; encrypted-media; picture-in-picture"
            scrolling="no"
            allowtransparency="true"
            allowfullscreen
            loading="eager"
          ></iframe>
        </div>
        <div class="hero-stage-foot">
          <span style="font-family:var(--font-display); font-size:17px; font-weight:700; color:var(--canvas);">${{esc(featured.title)}}</span>
          <a href="${{esc(featured.url)}}" target="_blank" rel="noopener noreferrer" class="stop-prop-link" style="font-family:var(--font-mono); font-size:11px; color:var(--cinema-accent); text-decoration:none;">Instagram ↗</a>
        </div>
      `;
      bindEmbedSkeleton(container.querySelector('.dark-embed-stage'), startGridQueueOnce);
      setTimeout(startGridQueueOnce, 800);
      container.addEventListener('click', (e) => {{
        if (e.target.closest('.stop-prop-link')) return;
        openModal(featured.id, container);
      }});
      container.addEventListener('keydown', (e) => {{
        if (e.key === 'Enter' || e.key === ' ') {{
          e.preventDefault();
          openModal(featured.id, container);
        }}
      }});
    }}

    function renderFilters() {{
      const bar = document.getElementById('filter-bar');
      bar.innerHTML = FILTERS.map(([key, label]) => {{
        const active = activeFilter === key;
        return `<button type="button" role="tab" data-filter="${{key}}" aria-selected="${{active}}" class="filter-tab ${{active ? 'is-active' : ''}}">${{esc(label)}}</button>`;
      }}).join('');

      bar.querySelectorAll('.filter-tab').forEach(btn => {{
        btn.addEventListener('click', () => {{
          pauseActiveEmbed(null);
          activeFilter = btn.dataset.filter;
          renderFilters();
          applyFilter();
        }});
      }});
    }}

    function mountGridOnce() {{
      const grid = document.getElementById('showcase-grid');
      const items = DATASET.posts;
      grid.innerHTML = items.map((post, idx) => {{
        const isPoster = post.mediaType === 'poster' || post.mediaType === 'carousel';
        const stageClass = isPoster ? 'dark-embed-stage dark-embed-stage--poster' : 'dark-embed-stage';
        const delayMs = (idx % 3) * 90;
        return `
          <article class="work-card" role="button" tabindex="0" data-post-id="${{esc(post.id)}}" data-handle="${{esc(post.handle)}}" data-media-type="${{esc(post.mediaType)}}" data-reveal style="--reveal-delay: ${{delayMs}}ms;" aria-label="${{esc(post.title)}}">
            <div class="${{stageClass}}">
                  ${{skeletonMarkup()}}
              <div class="dark-embed-mask-top"></div>
              <iframe
                data-src="${{esc(post.embedUrl)}}"
                title="${{esc(post.title)}} — @${{esc(post.handle)}}"
                class="dark-embed-iframe"
                data-embed-video="${{esc(post.id)}}"
                allow="autoplay; encrypted-media; picture-in-picture"
                scrolling="no"
                allowtransparency="true"
                allowfullscreen
                loading="eager"
              ></iframe>
                </div>
            <div class="card-body">
              <div class="card-meta-row card-detail-step">
                <span class="card-handle">@${{esc(post.handle)}}</span>
                <span class="card-format">${{esc(post.mediaType)}} / ${{esc(post.aspectRatio)}}</span>
              </div>
              <div class="card-detail-step">
                <h3 class="card-title">${{esc(post.title)}}</h3>
                ${{post.hindiTitle ? `<p class="card-hindi">${{esc(post.hindiTitle)}}</p>` : ''}}
              </div>
              <p class="card-note card-detail-step">${{esc(post.craftNotes)}}</p>
              <div class="card-tags card-detail-step">
                ${{(post.categoryTags || []).map(tag => `<span class="card-tag">${{esc(tag)}}</span>`).join('')}}
              </div>
              <div class="card-tools card-detail-step">
                ${{(post.toolsUsed || []).map(tool => `<span class="card-tool">${{esc(tool)}}</span>`).join('')}}
              </div>
              <div class="card-bottom-row card-detail-step">
                <span class="expand-icon" aria-hidden="true">${{expandIconSvg()}}</span>
                <a href="${{esc(post.url)}}" target="_blank" rel="noopener noreferrer" class="card-ig-link stop-prop-link">Instagram ↗</a>
              </div>
            </div>
          </article>
        `;
      }}).join('');

      grid.querySelectorAll('.work-card').forEach((card, order) => {{
        const stageEl = card.querySelector('.dark-embed-stage');
        const iframe = stageEl.querySelector('iframe');
        embedQueue.push({{
          order,
          card,
          stageEl,
          iframe,
          embedUrl: iframe.getAttribute('data-src'),
          started: false
        }});
        card.addEventListener('click', (e) => {{
          if (e.target.closest('.stop-prop-link')) return;
          openModal(card.dataset.postId, card);
        }});
        card.addEventListener('keydown', (e) => {{
          if (e.key === 'Enter' || e.key === ' ') {{
            e.preventDefault();
            openModal(card.dataset.postId, card);
          }}
        }});
      }});

      setupRevealObserver();
    }}

    function applyFilter() {{
      const grid = document.getElementById('showcase-grid');
      grid.querySelectorAll('.work-card').forEach(card => {{
        const match = isCardVisibleForFilter(card, activeFilter);
        card.classList.toggle('is-filtered-out', !match);
        if (match) {{
          card.classList.add('is-revealed');
        }}
      }});
      reprioritizeEmbedQueue();
    }}

    function renderPipeline(animateSwitch) {{
      const tabs = document.getElementById('pipeline-tabs');
      tabs.innerHTML = PIPELINE_STAGES.map((stage, idx) => {{
        const active = idx === activePipelineIdx;
        return `
          <button type="button" role="tab" data-stage-idx="${{idx}}" aria-selected="${{active}}" class="pipeline-tab ${{active ? 'is-active' : ''}}">
            <span class="pipeline-tab-num">${{stage.number}} / Stage</span>
            <span class="pipeline-tab-title">${{esc(stage.title)}}</span>
          </button>
        `;
      }}).join('');

      tabs.querySelectorAll('.pipeline-tab').forEach(btn => {{
        btn.addEventListener('click', () => {{
          pauseActiveEmbed(null);
          activePipelineIdx = Number(btn.dataset.stageIdx);
          renderPipeline(true);
        }});
      }});

      const stage = PIPELINE_STAGES[activePipelineIdx];
      const panel = document.getElementById('pipeline-panel');
      if (animateSwitch) {{
        panel.classList.remove('panel-animate');
        void panel.offsetWidth;
        panel.classList.add('panel-animate');
      }}
      panel.innerHTML = `
        <div>
          <div style="display:flex; align-items:baseline; gap:10px;">
            <span style="font-family:var(--font-mono); font-size:12px; color:var(--vermilion); letter-spacing:0.1em;">${{stage.number}} /</span>
            <h3 id="active-pipeline-title" class="display-h3" style="font-size:28px;">${{esc(stage.title)}}</h3>
          </div>
          <p style="margin:14px 0 0; font-size:15.5px; color:rgba(21,20,19,0.9); line-height:1.65;">${{esc(stage.summary)}}</p>
          <ul class="pipeline-list">
            ${{stage.details.map(d => `<li><span class="pipeline-bar-marker"></span><span>${{esc(d)}}</span></li>`).join('')}}
          </ul>
        </div>
        <div class="pipeline-side">
          <div>
            <p class="footer-label">Tools Used Here</p>
            <div class="tool-chips">
              ${{stage.tools.map(t => `<span class="tool-chip">${{esc(t)}}</span>`).join('')}}
            </div>
          </div>
          <div class="check-box">
            <p class="eyebrow" style="font-size:10.5px;">${{esc(stage.checkLabel)}}</p>
            <p style="margin:6px 0 0; font-size:14px; font-weight:500; color:var(--ink); line-height:1.55;">${{esc(stage.checkValue)}}</p>
          </div>
        </div>
      `;
    }}

    function renderModal() {{
      const modal = document.getElementById('screening-modal');
      const card = document.getElementById('modal-card');
      if (!selectedPostId) {{
        pauseActiveEmbed(null);
        const existingIframe = card.querySelector('iframe');
        if (existingIframe) existingIframe.setAttribute('src', 'about:blank');
        modal.classList.remove('is-open');
        card.innerHTML = '';
        document.body.style.overflow = '';
        return;
      }}
      const filtered = getFilteredPosts();
      const pool = filtered.some(p => p.id === selectedPostId) ? filtered : DATASET.posts;
      const idx = pool.findIndex(p => p.id === selectedPostId);
      const post = pool[idx];
      if (!post) return;

      const isPoster = post.mediaType === 'poster' || post.mediaType === 'carousel';
      const modalStageClass = isPoster ? 'modal-embed-stage modal-embed-stage--poster' : 'modal-embed-stage';
      const counterStr = String(idx + 1).padStart(2, '0') + ' / ' + String(pool.length).padStart(2, '0');
      const modalEmbedSrc = post.embedUrl + (post.embedUrl.includes('?') ? '&' : '?') + 'autoplay=1';

      card.innerHTML = `
        <div class="modal-topbar">
          <div style="display:flex; align-items:center; gap:12px; font-family:var(--font-mono); font-size:11px; text-transform:uppercase; letter-spacing:0.08em;">
            <span style="color:var(--cinema-accent);">@${{esc(post.handle)}}</span>
            <span id="modal-post-title" style="color:var(--canvas);">${{esc(post.title)}}</span>
          </div>
          <div class="modal-controls">
            <span style="font-family:var(--font-mono); font-size:11px; color:var(--cinema-muted); margin-right:6px;">${{counterStr}}</span>
            <button id="modal-prev-btn" type="button" class="modal-icon-btn" aria-label="Previous">←</button>
            <button id="modal-next-btn" type="button" class="modal-icon-btn" aria-label="Next">→</button>
            <button id="modal-close-btn" type="button" class="modal-close" aria-label="Close">✕</button>
          </div>
        </div>
        <div class="modal-split">
          <div class="modal-body-dark">
            <div class="${{modalStageClass}}">
                  ${{skeletonMarkup()}}
              <div class="dark-embed-mask-top"></div>
              <iframe
                src="${{esc(modalEmbedSrc)}}"
                title="Instagram Live Embed — ${{esc(post.title)}}"
                class="modal-embed-iframe"
                data-embed-video="modal-${{esc(post.id)}}"
                allow="autoplay; encrypted-media; picture-in-picture"
                scrolling="no"
                allowtransparency="true"
                allowfullscreen
              ></iframe>
                </div>
          </div>
          <div class="modal-details-panel">
            <div style="display:flex; flex-direction:column; gap:18px;">
              <div>
                <p class="modal-detail-label">${{esc(post.mediaType)}} / ${{esc(post.aspectRatio)}} — ${{esc(post.date)}}</p>
                <h3 class="display-h3" style="font-size:25px; color:var(--canvas);">${{esc(post.title)}}</h3>
                ${{post.hindiTitle ? `<p style="margin:6px 0 0; font-size:14.5px; color:var(--cinema-muted);">${{esc(post.hindiTitle)}}</p>` : ''}}
              </div>
              <div>
                <p class="modal-detail-label">Editorial Breakdown</p>
                <p style="margin:0; font-size:14.5px; line-height:1.68; color:var(--cinema-soft);">${{esc(post.craftNotes)}}</p>
              </div>
              <div>
                <p class="modal-detail-label">Focus Areas</p>
                <div class="card-tags">
                  ${{(post.categoryTags || []).map(tag => `<span class="card-tag">${{esc(tag)}}</span>`).join('')}}
                </div>
              </div>
              <div>
                <p class="modal-detail-label">Production Stack</p>
                <div class="card-tools">
                  ${{(post.toolsUsed || []).map(tool => `<span class="card-tool">${{esc(tool)}}</span>`).join('')}}
                </div>
              </div>
            </div>
            <div style="padding-top:16px; border-top:1px solid var(--cinema-border);">
              <a href="${{esc(post.url)}}" target="_blank" rel="noopener noreferrer" class="btn-primary" style="width:100%; padding:11px 16px; font-family:var(--font-mono); font-size:11px; text-transform:uppercase; letter-spacing:0.08em;">Open on Instagram ↗</a>
            </div>
          </div>
        </div>
      `;

      modal.classList.add('is-open');
      document.body.style.overflow = 'hidden';

      const modalStage = card.querySelector('.modal-embed-stage');
      bindEmbedSkeleton(modalStage);
      const modalIframe = card.querySelector('iframe');
      if (modalIframe) {{
        markEmbedActive(modalIframe);
      }}

      document.getElementById('modal-close-btn').addEventListener('click', closeModal);
      document.getElementById('modal-prev-btn').addEventListener('click', () => stepModal(-1));
      document.getElementById('modal-next-btn').addEventListener('click', () => stepModal(1));
    }}

    function openModal(postId, triggerEl) {{
      pauseActiveEmbed(null);
      lastTriggerEl = triggerEl || null;
      selectedPostId = postId;
      renderModal();
    }}

    function closeModal() {{
      pauseActiveEmbed(null);
      selectedPostId = null;
      renderModal();
      if (lastTriggerEl && typeof lastTriggerEl.focus === 'function') {{
        lastTriggerEl.focus();
      }}
    }}

    function stepModal(delta) {{
      pauseActiveEmbed(null);
      const filtered = getFilteredPosts();
      const pool = filtered.some(p => p.id === selectedPostId) ? filtered : DATASET.posts;
      const idx = pool.findIndex(p => p.id === selectedPostId);
      if (idx < 0) return;
      selectedPostId = pool[(idx + delta + pool.length) % pool.length].id;
      renderModal();
    }}

    document.getElementById('screening-modal').addEventListener('click', (e) => {{
      if (e.target.id === 'screening-modal') closeModal();
    }});

    window.addEventListener('keydown', (e) => {{
      if (!selectedPostId) return;
      if (e.key === 'Escape') closeModal();
      if (e.key === 'ArrowRight') stepModal(1);
      if (e.key === 'ArrowLeft') stepModal(-1);
    }});

    window.addEventListener('scroll', () => {{
      const h = document.documentElement.scrollHeight - window.innerHeight;
      const pct = h > 0 ? Math.min(100, Math.max(0, (window.scrollY / h) * 100)) : 0;
      document.getElementById('scroll-progress').style.width = pct + '%';
    }}, {{ passive: true }});

    const mobileBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');
    mobileBtn.addEventListener('click', () => {{
      pauseActiveEmbed(null);
      const open = mobileMenu.classList.toggle('is-open');
      mobileBtn.setAttribute('aria-expanded', String(open));
      mobileBtn.setAttribute('aria-label', open ? 'Close navigation menu' : 'Open navigation menu');
      mobileBtn.textContent = open ? '✕' : '≡';
    }});
    document.querySelectorAll('.mobile-nav-link').forEach(a => {{
      a.addEventListener('click', () => {{
        pauseActiveEmbed(null);
        mobileMenu.classList.remove('is-open');
        mobileBtn.setAttribute('aria-expanded', 'false');
        mobileBtn.textContent = '≡';
      }});
    }});

    renderHeroFeatured();
    renderFilters();
    mountGridOnce();
    renderPipeline(false);
    setupRevealObserver();
  </script>
</body>
</html>
"""

OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
OUT_HTML.write_text(html_doc, encoding="utf-8")
print(f"Built v6 standalone portfolio HTML ({len(html_doc):,} bytes) -> {OUT_HTML}")
