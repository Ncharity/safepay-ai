"""Exercise a running local app in a temporary Edge profile using fictional text."""

from playwright.sync_api import expect, sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1400, "height": 980})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto("http://127.0.0.1:8100/", wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.screenshot(path="docs/checker.png", full_page=True)
    page.set_viewport_size({"width": 390, "height": 844})
    page.screenshot(path="docs/mobile.png", full_page=True)
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.set_viewport_size({"width": 1400, "height": 980})
    page.get_by_text("Fake prize", exact=True).click()
    page.get_by_text("Analyse message", exact=True).click()
    expect(page.get_by_text("High risk", exact=True)).to_be_visible(timeout=30000)
    print("Local AI:", page.get_by_text("Local AI summary", exact=False).count())
    page.screenshot(path="docs/result.png", full_page=True)
    page.get_by_text("Helpful", exact=True).click()
    expect(page.get_by_text("Saved", exact=True)).to_be_visible()
    page.get_by_text("Analytics", exact=True).click()
    expect(page.locator(".recharts-surface").first).to_be_visible()
    expect(page.get_by_text("Feedback", exact=True)).to_be_visible()
    page.emulate_media(reduced_motion="reduce")
    page.wait_for_timeout(1800)  # Let Recharts finish its entrance transition.
    page.screenshot(path="docs/analytics.png", full_page=True)
    page.get_by_text("History", exact=True).click()
    page.get_by_label("Delete saved result").click()
    expect(page.get_by_text("No saved results yet")).to_be_visible()
    page.get_by_text("Scam checker", exact=True).click()
    page.get_by_text("Upload screenshot", exact=True).click()
    sample = browser.new_page()
    sample.set_content(
        '<p style="font:38px Arial;padding:48px">Please send your PIN now</p>'
    )
    png = sample.locator("p").screenshot()
    page.locator("input").set_input_files(
        {"name": "sample.png", "mimeType": "image/png", "buffer": png}
    )
    import re

    expect(page.locator("textarea")).to_have_value(
        re.compile("send your PIN", re.IGNORECASE), timeout=25000
    )
    print("OCR review:", page.locator("textarea").input_value())
    page.screenshot(path="docs/screenshot-review.png", full_page=True)
    page.get_by_text("Awareness centre", exact=True).click()
    expect(page.get_by_text("Spot social engineering")).to_be_visible()
    page.screenshot(path="docs/awareness.png", full_page=True)
    assert not errors, errors
    browser.close()
