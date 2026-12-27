# Instagram Intake Checklist (2-Minute Live Media Sync)

During the automated build on **2026-12-27**, Instagram redirected unauthenticated requests to both `@truthwarrior999` and `@solvermindset` behind a login wall (`/accounts/login/`) and returned HTTP `429` on background endpoints.

In accordance with the **Strict No-Fabrication Rule**, zero captions, permalinks, metrics, or stock thumbnails were invented. Every awaiting slot is clearly labeled and ready to populate in under 2 minutes using either option below.

---

## Option A — One-Command Sync with Browser Cookies (Recommended)

1. Open Chrome/Edge logged into Instagram.
2. Export `instagram.com` cookies in Netscape format (`cookies.txt`) using a standard cookies exporter extension and place `cookies.txt` in the project root (already git-ignored via `.gitignore`).
3. Run:
   ```bash
   npm run sync:ig
   ```
4. The script (`scripts/fetch_instagram.py`) automatically:
   - Fetches the latest 8 posts/reels from `@truthwarrior999` and `@solvermindset`.
   - Downloads and compresses thumbnails to WebP under `public/assets/instagram/<handle>/`.
   - Updates `src/data/instagram-posts.json` with real permalinks, captions, dates, and public engagement counts.

---

## Option B — Manual Paste (Zero Extensions Needed)

1. Save 6–10 real cover thumbnails (`.webp` or `.jpg`) into:
   - `public/assets/instagram/truthwarrior999/`
   - `public/assets/instagram/solvermindset/`
2. Open `src/data/instagram-posts.json` and update each item's:
   - `url`: Direct Instagram permalink (`https://www.instagram.com/reel/...` or `/p/...`)
   - `localThumbnail`: Path to your saved image (e.g., `/assets/instagram/solvermindset/disruption.webp`)
   - `captionExcerpt`: Real caption excerpt
   - `syncStatus`: Change `"awaiting_media"` to `"live_synced"`
3. Open `src/data/profile.json` and add your active `phone` (WhatsApp/mobile number) if you want it visible in the contact footer and 1-page print dossier.
