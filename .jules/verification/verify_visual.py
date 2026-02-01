from playwright.sync_api import sync_playwright
import os

def verify_visual():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        file_path = os.path.abspath("index.html")
        page.goto(f"file://{file_path}")

        # 1. Verify Leader Tab 1
        # Hide login, show leader
        page.evaluate("document.getElementById('screen-login').classList.add('hidden')")
        page.evaluate("document.getElementById('screen-leader').classList.remove('hidden')")

        # Ensure tab 1 is visible (default, but good to be sure)
        page.evaluate("switchLeaderTab(1)")

        # Take screenshot of Leader Tab 1
        # We target the card
        element = page.locator("#l-tab-1")
        element.screenshot(path=".jules/verification/leader_tab_1.png")
        print("Screenshot saved: .jules/verification/leader_tab_1.png")

        # 2. Verify Modal Assign
        # Reset visibility (hide leader for clarity, though modal is on top)
        # Show modal assign
        page.evaluate("document.getElementById('modal-assign').classList.remove('hidden')")

        # Take screenshot of Modal Assign
        element = page.locator("#modal-assign")
        element.screenshot(path=".jules/verification/modal_assign.png")
        print("Screenshot saved: .jules/verification/modal_assign.png")

        browser.close()

if __name__ == "__main__":
    verify_visual()
