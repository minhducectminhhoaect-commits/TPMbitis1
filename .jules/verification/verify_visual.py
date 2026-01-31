
import os
import time
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Mock the API to hang so we can capture the screenshot
        def handle_route(route):
            print("Route intercepted, holding...")
            # Hold for 2 seconds then fulfill
            time.sleep(2)
            route.fulfill(
                status=200,
                content_type="application/json",
                body='{"message": "Success", "data": []}'
            )

        # Intercept requests to the Google Script URL
        page.route("**/*macros/s/*", handle_route)

        # Load the file
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # Setup environment: Logged in as Leader
        page.evaluate("""
            currentUser = {fullname: 'Test User', role: 'leader'};
            showScreen('screen-leader');
        """)

        # Fill form to pass validation
        page.select_option("#l-chuyen", "May 1")
        page.fill("#l-msts", "MS-123")
        page.evaluate("document.getElementById('l-time').value = '2023-10-27T10:00'")

        # Click the button
        btn = page.locator("#l-tab-1 button", has_text="Gửi Báo Cáo")

        # We click, which triggers the fetch. The fetch will be intercepted and held by handle_route.
        # However, handle_route blocks the Python thread if we sleep there.
        # This prevents us from taking a screenshot while it sleeps!

        # Better approach:
        # Don't sleep in handle_route. Just don't fulfill immediately.
        # But we need to keep the script running.

        # Actually, let's use page.evaluate to click.
        # The click returns immediately. The fetch starts in background.
        # Then we take screenshot.
        # Then we unblock the route.

        # To unblock the route, we need communication.
        # Or simpler:
        # Just use handle_route to fulfill, but check the UI state *before* the route fulfills?
        # The route handler runs in the python thread. If we sleep there, we can't take screenshot.

        # Correct approach with sync_playwright:
        # 1. Click button (non-blocking if possible, or trigger via evaluate)
        # 2. Wait for button to be disabled.
        # 3. Take screenshot.
        # 4. Allow request to complete (or just close browser).

        # But if the request completes too fast?
        # We need the request to be slow.
        # If we can't sleep in handle_route without blocking main thread...

        # Use an infinite loop/wait in handle_route? No.

        # How about we just don't set a route handler, and let it fail?
        # If it fails, it might be fast.

        # Let's try to just click and immediately screenshot.
        # Since local file to google script is cross-network, it might take > 10ms.
        # But we want to be sure.

        # Let's use `page.click()` which waits for actionability.
        # Then verify state.

        print("Clicking...")
        page.click("#l-tab-1 button") # This triggers fetch

        # Wait for "Đang gửi..."
        page.wait_for_selector("button:disabled", state="visible")

        # Take screenshot
        output_path = ".jules/verification/loading_state.png"
        page.screenshot(path=output_path)
        print(f"Screenshot saved to {output_path}")

        browser.close()

if __name__ == "__main__":
    run()
