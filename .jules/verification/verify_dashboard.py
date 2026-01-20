
import os
import json
from playwright.sync_api import sync_playwright

def verify_dashboard():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        # Mock API calls
        def handle_route(route):
            post_data = route.request.post_data_json
            action = post_data.get('action')
            print(f"Intercepted action: {action}")

            if action == 'login':
                route.fulfill(
                    status=200,
                    content_type='application/json',
                    body=json.dumps({
                        "username": "leader",
                        "fullname": "Leader Test",
                        "role": "leader"
                    })
                )
            elif action == 'get_dashboard':
                route.fulfill(
                    status=200,
                    content_type='application/json',
                    body=json.dumps({
                        "data": [
                            {"chuyen": "May 1", "gio_hu": "2023-10-26T08:00:00", "gio_xong": "2023-10-26T09:00:00", "ten_bao_tri": "Tech A"},
                            {"chuyen": "May 2", "gio_hu": "2023-10-26T10:00:00", "gio_xong": "2023-10-26T11:00:00", "ten_bao_tri": "Tech B"}
                        ]
                    })
                )
            elif action == 'leader_get_open': # Called on login restoration
                 route.fulfill(status=200, content_type='application/json', body=json.dumps({"data": []}))
            else:
                route.continue_()

        # Intercept any request ending in /exec (Google Apps Script)
        page.route("**/exec", handle_route)

        # Go to file
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # Login
        page.fill("#log-user", "leader")
        page.fill("#log-pass", "123")
        page.click("button:has-text('Đăng Nhập')")

        # Wait for Leader Screen
        page.wait_for_selector("#screen-leader:not(.hidden)")

        # Click "Xem Dashboard Chi Tiết"
        page.click("button:has-text('Xem Dashboard Chi Tiết')")

        # Wait for Dashboard
        page.wait_for_selector("#screen-dashboard:not(.hidden)")

        # Wait for data to load (KPI total should be 2)
        page.wait_for_function("document.getElementById('kpi-total').innerText === '2'")

        # Take screenshot
        screenshot_path = ".jules/verification/dashboard_verified.png"
        page.screenshot(path=screenshot_path)
        print(f"Screenshot saved to {screenshot_path}")

        browser.close()

if __name__ == "__main__":
    verify_dashboard()
