#!/usr/bin/env python3
"""
Playwright v5 responsive UI & scroll-reveal QA test for Gaurav's PAF Bootcamp portfolio.
Verifies all 11 live reels & posters across Desktop (1440x900), Tablet (1024x768), Mobile (390x844).
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

HTML_PATH = Path("/working_dir/c_d721eefe3c334018/artifacts/file_generation/ttl=63d/output/gaurav-paf-portfolio.html")
SHOT_DIR = Path("/working_dir/c_d721eefe3c334018/artifacts/file_generation/ttl=63d/intermediate/gaurav-paf-portfolio/qa_screenshots")
SHOT_DIR.mkdir(parents=True, exist_ok=True)

FORBIDDEN = [
    "application portfolio",
    "print / save",
    "craft notes",
    "reels & video",
    "·",
    "•",
    "profile.json",
    "npm run sync:ig",
]

REQUIRED_CODES = [
    "Dg5ocQlq85P",
    "DhOkkU6tor_",
    "DhMCTT2tKcc",
    "DhFO8xYtGTj",
    "DhGV73YNUUX",
    "DhTKjAeBIaR",
    "DghXVbixZeS",
    "DhJ8o_kN1Pw",
    "DhDVumnBgHX",
    "DgxGw49hGDS",
    "DhUrGEODduQ",
]

VIEWPORTS = [
    ("desktop_1440", 1440, 900),
    ("tablet_1024", 1024, 768),
    ("mobile_390", 390, 844),
]

def scroll_entire_page(page):
    total_h = page.evaluate("document.documentElement.scrollHeight")
    step = 480
    y = 0
    while y <= total_h + step:
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(120)
        y += step
    page.wait_for_timeout(550)

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/chromium", headless=True)
        for label, w, h in VIEWPORTS:
            ctx = browser.new_context(viewport={"width": w, "height": h}, ignore_https_errors=True)
            page = ctx.new_page()
            console_errors = []
            page_errors = []
            page.on("console", lambda m: console_errors.append(m.text) if (m.type == "error" and "upgrade-insecure-requests" not in m.text) else None)
            page.on("pageerror", lambda e: page_errors.append(str(e)))

            page.goto(HTML_PATH.as_uri(), wait_until="domcontentloaded")
            page.wait_for_timeout(750)

            scroll_entire_page(page)

            # Assert 100% of [data-reveal] elements revealed
            reveal_stats = page.evaluate("""() => {
                const all = Array.from(document.querySelectorAll('[data-reveal]'));
                const revealed = all.filter(el => el.classList.contains('is-revealed'));
                return { total: all.length, revealed: revealed.length };
            }""")
            assert reveal_stats["revealed"] == reveal_stats["total"], f"{label}: unrevealed elements: {reveal_stats}"

            # Zero horizontal overflow
            overflow = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            assert overflow <= 1, f"{label}: horizontal overflow {overflow}px"

            # Forbidden strings & phone
            body_text = page.evaluate("document.body.innerText")
            body_lower = body_text.lower()
            assert "8818818806" in body_text or "88188 18806" in body_text
            for bad in FORBIDDEN:
                assert bad not in body_lower, f"{label}: forbidden string found: {bad!r}"

            # Verify all 11 cards and all required shortcodes
            cards = page.locator("#showcase-grid .work-card")
            assert cards.count() == 11, f"{label}: expected 11 cards, got {cards.count()}"
            assert page.locator("#showcase-grid .work-card .card-note").count() == 11
            assert page.locator("iframe").count() == 12, f"{label}: expected 12 iframes"

            iframe_srcs = page.evaluate("Array.from(document.querySelectorAll('#showcase-grid iframe')).map(f => f.src)")
            for code in REQUIRED_CODES:
                assert any(code in s for s in iframe_srcs), f"{label}: missing embed for {code}"

            # Verify DhMCTT2tKcc is under @solvermindset
            dh_handle = page.locator('#showcase-grid .work-card[data-post-id="ig-DhMCTT2tKcc"]').get_attribute("data-handle")
            assert dh_handle == "solvermindset", f"{label}: DhMCTT2tKcc handle is {dh_handle}, expected solvermindset"

            # Verify filter counts (All 11, @truthwarrior999 4, @solvermindset 7, Posters 1)
            page.locator('[data-filter="truthwarrior999"]').click()
            page.wait_for_timeout(180)
            assert page.locator("#showcase-grid .work-card").count() == 4
            page.locator('[data-filter="solvermindset"]').click()
            page.wait_for_timeout(180)
            assert page.locator("#showcase-grid .work-card").count() == 7
            page.locator('[data-filter="posters"]').click()
            page.wait_for_timeout(180)
            assert page.locator("#showcase-grid .work-card").count() == 1
            page.locator('[data-filter="all"]').click()
            page.wait_for_timeout(200)
            assert page.locator("#showcase-grid .work-card").count() == 11

            # Click a newly added card (DhFO8xYtGTj) to open dark-room modal
            page.locator('#showcase-grid .work-card[data-post-id="ig-DhFO8xYtGTj"] .card-body').click()
            page.wait_for_timeout(350)
            assert page.locator("#screening-modal.is-open").count() == 1
            modal_src = page.locator("#screening-modal iframe").get_attribute("src")
            assert "DhFO8xYtGTj/embed/" in (modal_src or "")
            page.keyboard.press("Escape")
            page.wait_for_timeout(150)
            assert page.locator("#screening-modal.is-open").count() == 0

            assert len(console_errors) == 0, f"{label}: console errors: {console_errors}"
            assert len(page_errors) == 0, f"{label}: page errors: {page_errors}"
            print(f"[PASS] {label} ({w}x{h}) — 11 cards (7 @solvermindset, 4 @truthwarrior999, 1 poster), reveals {reveal_stats['revealed']}/{reveal_stats['total']}, 0 errors.")
            ctx.close()
        browser.close()

if __name__ == "__main__":
    run()
