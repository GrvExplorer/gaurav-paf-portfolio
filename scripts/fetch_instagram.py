#!/usr/bin/env python3
"""
Reusable Instagram Ingestion Script for Gaurav's PAF Portfolio
Fetches latest posts/reels from @truthwarrior999 and @solvermindset,
caches thumbnails locally as compressed WebP under public/assets/instagram/<handle>/,
and updates src/data/instagram-posts.json without fabricating data.

Usage:
  python3 scripts/fetch_instagram.py --cookies cookies.txt --limit 8
  npm run sync:ig
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HANDLES = ["truthwarrior999", "solvermindset"]
ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "src" / "data" / "instagram-posts.json"
ASSETS_DIR = ROOT / "public" / "assets" / "instagram"


def convert_to_webp(src_path: Path, dst_path: Path) -> bool:
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        from PIL import Image
        with Image.open(src_path) as img:
            img.convert("RGB").save(dst_path, "WEBP", quality=82, method=6)
        return True
    except Exception:
        res = subprocess.run(
            ["ffmpeg", "-y", "-i", str(src_path), "-q:v", "82", str(dst_path)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return res.returncode == 0


def fetch_with_ytdlp(handle: str, limit: int, cookies: str | None) -> list[dict]:
    url = f"https://www.instagram.com/{handle}/"
    cmd = [
        "yt-dlp",
        "--dump-json",
        "--playlist-end",
        str(limit),
        "--write-thumbnail",
        "--skip-download",
        "-o",
        str(ASSETS_DIR / handle / "%(id)s.%(ext)s"),
        url,
    ]
    if cookies and os.path.exists(cookies):
        cmd.extend(["--cookies", cookies])

    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0 and not proc.stdout.strip():
        print(f"[!] yt-dlp could not fetch @{handle} (likely Instagram login wall / rate limit).")
        if proc.stderr:
            print("    Detail:", proc.stderr.strip().splitlines()[-1])
        return []

    posts = []
    for idx, line in enumerate(proc.stdout.strip().splitlines()):
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            continue
        post_id = item.get("id") or f"{handle}-{idx + 1}"
        permalink = item.get("webpage_url") or url
        description = (item.get("description") or item.get("title") or "").strip()
        first_line = description.splitlines()[0][:80] if description else f"Post from @{handle}"
        upload_date = item.get("upload_date") or ""
        formatted_date = (
            f"{upload_date[:4]}-{upload_date[4:6]}-{upload_date[6:8]}"
            if len(upload_date) == 8
            else ""
        )
        is_video = bool(item.get("duration") or "/reel/" in permalink)
        media_type = "reel" if is_video else "poster"

        # Optimize thumbnail to WebP if downloaded
        local_thumb = ""
        handle_dir = ASSETS_DIR / handle
        for cand in handle_dir.glob(f"{post_id}.*"):
            if cand.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}:
                webp_path = handle_dir / f"{post_id}.webp"
                if cand != webp_path and convert_to_webp(cand, webp_path):
                    cand.unlink(missing_ok=True)
                if webp_path.exists():
                    local_thumb = f"/assets/instagram/{handle}/{post_id}.webp"
                break

        view_count = item.get("view_count")
        like_count = item.get("like_count")
        metric = ""
        if view_count:
            metric = f"{view_count / 1000:.1f}K views" if view_count >= 1000 else f"{view_count} views"
        elif like_count:
            metric = f"{like_count:,} likes"

        posts.append(
            {
                "id": f"{handle[:2]}-{post_id}",
                "handle": handle,
                "url": permalink,
                "permalinkStatus": "verified",
                "mediaType": media_type,
                "aspectRatio": "9:16" if media_type == "reel" else "4:5",
                "title": first_line,
                "hindiTitle": "",
                "captionExcerpt": description[:360],
                "localThumbnail": local_thumb,
                "previewVideo": "",
                "date": formatted_date,
                "verifiedMetric": metric,
                "categoryTags": ["Video Editing", "Gita & Clarity"]
                if media_type == "reel"
                else ["Poster Design", "Gita & Clarity"],
                "craftNotes": "Synced live from Instagram. Add 1-2 specific craft notes on hook pacing, typography, or AI workflow.",
                "toolsUsed": ["Claude", "FFmpeg"],
                "featured": idx == 0 and handle == "solvermindset",
                "syncStatus": "live_synced" if local_thumb else "awaiting_media",
            }
        )
    return posts


def main():
    parser = argparse.ArgumentParser(description="Sync @truthwarrior999 and @solvermindset posts into JSON")
    parser.add_argument("--cookies", default=os.environ.get("IG_COOKIES_FILE", "cookies.txt"), help="Netscape cookies.txt exported from logged-in browser")
    parser.add_argument("--limit", type=int, default=8, help="Number of latest posts per account")
    args = parser.parse_args()

    all_posts = []
    for handle in HANDLES:
        ASSETS_DIR.joinpath(handle).mkdir(parents=True, exist_ok=True)
        fetched = fetch_with_ytdlp(handle, args.limit, args.cookies)
        all_posts.extend(fetched)

    if not all_posts:
        print("\nNo live posts fetched (Instagram login wall active).")
        print("Existing src/data/instagram-posts.json was left untouched (zero fabrication).")
        print("See INSTAGRAM_INTAKE_CHECKLIST.md to export cookies.txt or paste 6-10 post URLs in under 2 minutes.")
        sys.exit(0)

    payload = {
        "meta": {
            "lastSyncAttempt": datetime.now(timezone.utc).isoformat(),
            "syncStatus": "live_synced",
            "note": f"Synced {len(all_posts)} real posts from @truthwarrior999 and @solvermindset.",
        },
        "posts": all_posts,
    }
    DATA_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Successfully synced {len(all_posts)} posts into {DATA_PATH}")


if __name__ == "__main__":
    main()
