
import os
import time
from playwright.sync_api import sync_playwright

def verify_a11y(page):
    cwd = os.getcwd()
    page.goto(f"file://{cwd}/index.html")

    # 1. Verify Modals have role=dialog
    modals = ['modal-detail', 'modal-history', 'modal-assign', 'modal-finish', 'modal-action']
    for mid in modals:
        loc = page.locator(f"#{mid}")
        role = loc.get_attribute("role")
        print(f"Modal #{mid} role: {role}")
        assert role == "dialog"

        aria_modal = loc.get_attribute("aria-modal")
        print(f"Modal #{mid} aria-modal: {aria_modal}")
        assert aria_modal == "true"

        lbl = loc.get_attribute("aria-labelledby")
        print(f"Modal #{mid} aria-labelledby: {lbl}")
        assert lbl is not None

    # 2. Verify Close Button in modal-detail
    # We need to target the X button specifically. It has class 'secondary' and text 'X'.
    # In my update, I added aria-label="Đóng".
    close_btn = page.locator("#modal-detail .header button.secondary")
    label = close_btn.get_attribute("aria-label")
    print(f"Detail close button aria-label: {label}")
    assert label == "Đóng"

    # 3. Verify Alert Box role
    # The alert box is hidden by default in tech screen or just present.
    # The static one in tech screen: <div id="tech-alert-area" class="hidden"><div class="alert-box" role="alert">...</div></div>
    # The class is .alert-box.
    alert_box = page.locator("#tech-alert-area .alert-box")
    role_alert = alert_box.get_attribute("role")
    print(f"Alert box role: {role_alert}")
    assert role_alert == "alert"

    # 4. Take a screenshot of the detail modal open to show it looks normal
    # Open modal
    page.evaluate("document.getElementById('modal-detail').classList.remove('hidden')")
    page.screenshot(path=".jules/verification/modal_verification.png")
    print("Screenshot saved.")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        verify_a11y(page)
        browser.close()
