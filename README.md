# Gaurav — Application Portfolio for Acharya Prashant Foundation (7-Day Social Media Bootcamp)

A bespoke, publication-grade editorial web portfolio built for **PrashantAdvait Foundation's 7-Day Free Online Social Media Bootcamp** and Foundation Social Media Team application.

## Quick Start

```bash
npm install
npm run dev
```

Open the local URL printed by Vite (default `http://localhost:5173`).

## Sync Real Instagram Posts (`@truthwarrior999` & `@solvermindset`)

1. Place your exported `cookies.txt` in the project root (see `INSTAGRAM_INTAKE_CHECKLIST.md`).
2. Run:
   ```bash
   npm run sync:ig
   ```
This runs `scripts/fetch_instagram.py`, downloads and compresses real thumbnails to WebP under `public/assets/instagram/<handle>/`, and updates `src/data/instagram-posts.json`.

## Update Contact Details

Edit `src/data/profile.json` to update email, phone/WhatsApp, location, or page bios without touching any UI code.

## Run Playwright Responsive & Functional UI Tests

```bash
npm run build
npm run test:ui
```

Tests desktop (`1440×900`), tablet (`1024×768`), and mobile (`390×844`) for zero console errors, zero broken images, zero horizontal overflow, filter tab transitions, Dark-Room Screening Modal keyboard navigation (`Esc`, `ArrowLeft`, `ArrowRight`), and all 4 pipeline stages.

## Free Live Deployment (Under 2 Minutes)

### Vercel
1. Push this folder to a GitHub repository.
2. Go to [vercel.com/new](https://vercel.com/new), import the repo, keep the auto-detected **Vite** preset (`npm run build`, output `dist`), and click **Deploy**.

### Cloudflare Pages
1. Push this folder to GitHub.
2. In Cloudflare Dashboard → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
3. Set Build command to `npm run build` and Build output directory to `dist`, then deploy.
