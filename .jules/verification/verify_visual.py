import os
import json
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load local file
        cwd = os.getcwd()
        page.goto(f'file://{cwd}/index.html')

        # Mock Login to show Leader screen
        user_data = json.dumps({"fullname": "Test User", "role": "leader"})
        page.evaluate(f"localStorage.setItem('tpm_user', '{user_data}')")
        page.evaluate("checkAutoLogin()")

        # Wait for form to appear
        page.wait_for_selector("#l-tab-1")

        # Take screenshot of the form area
        # We focus on the card
        element = page.locator("#l-tab-1")
        element.screenshot(path=".jules/verification/leader_form_labels.png")
        print("Screenshot saved to .jules/verification/leader_form_labels.png")

        browser.close()

if __name__ == '__main__':
    run()
