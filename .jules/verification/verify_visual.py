
import os
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Mock data matching the structure expected by processDashboardData
        mock_dashboard_data = {
            "data": [
                {
                    "chuyen": "May 1",
                    "gio_hu": "2023-10-26T10:00:00.000Z",
                    "gio_chay_lai": "2023-10-26T11:00:00.000Z",
                    "ten_bao_tri": "Tech 1",
                    "gio_xong": "2023-10-26T10:50:00.000Z"
                },
                {
                    "chuyen": "May 2",
                    "gio_hu": "2023-10-26T12:00:00.000Z",
                    "gio_chay_lai": "2023-10-26T13:00:00.000Z",
                    "ten_bao_tri": "Tech 2",
                    "gio_xong": "2023-10-26T12:45:00.000Z"
                },
            ]
        }

        def handle_route(route):
            request = route.request
            if request.method == "POST":
                post_data = request.post_data_json
                if post_data and post_data.get("action") == "get_dashboard":
                    route.fulfill(json=mock_dashboard_data)
                    return
            route.continue_()

        # Intercept API calls
        page.route("**/exec", handle_route)

        # Inject Chart.js mock
        page.add_init_script("""
            window.Chart = class {
                constructor(ctx, config) {
                    this.ctx = ctx;
                    this.config = config;
                }
                destroy() {}
            };
        """)

        # Load page
        page.goto(f"file://{os.path.abspath('index.html')}")

        print("--- Step 1: Entering Dashboard ---")
        page.click("text=Xem Dashboard (Khách)")

        # Wait for data to load
        page.wait_for_function("document.getElementById('kpi-total').innerText !== '0'")

        # Take screenshot
        screenshot_path = ".jules/verification/dashboard_visual.png"
        page.screenshot(path=screenshot_path, full_page=True)
        print(f"Screenshot saved to {screenshot_path}")

        browser.close()

if __name__ == "__main__":
    run()
