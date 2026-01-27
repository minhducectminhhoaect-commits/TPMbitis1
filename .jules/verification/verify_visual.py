from playwright.sync_api import sync_playwright, Route
import json
import os

MOCK_DASHBOARD_DATA = {
    "data": [
        {"id": 1, "chuyen": "May 1", "ma_so": "M-001", "gio_hu": "2023-10-27T10:00:00.000Z", "gio_xong": "2023-10-27T11:00:00.000Z", "ten_bao_tri": "Tech A"},
        {"id": 2, "chuyen": "May 2", "ma_so": "M-002", "gio_hu": "2023-10-27T12:00:00.000Z", "gio_chay_lai": "2023-10-27T12:30:00.000Z", "ten_bao_tri": "Tech B"}
    ]
}

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        def handle_route(route: Route):
            try:
                post_data = route.request.post_data_json
                action = post_data.get("action")
                if action == "get_dashboard":
                    route.fulfill(status=200, content_type="application/json", body=json.dumps(MOCK_DASHBOARD_DATA))
                elif action == "login":
                    route.fulfill(status=200, body=json.dumps({"fullname": "Admin", "role": "leader"}))
                else:
                    route.continue_()
            except:
                route.continue_()

        page.route("**/exec", handle_route)
        page.goto(f"file://{os.getcwd()}/index.html")

        # Add mock Chart to avoid CDN failure if offline (though headless usually has access, sometimes safe to mock)
        page.add_init_script("""
            window.Chart = class {
                constructor(ctx, config) { this.ctx = ctx; this.config = config; }
                destroy() {}
            };
        """)

        # Go to Dashboard
        page.fill("#log-user", "admin")
        page.fill("#log-pass", "123")
        page.click("button[onclick='handleLogin()']")
        page.wait_for_selector("text=Xem Dashboard Chi Tiết")
        page.click("text=Xem Dashboard Chi Tiết")

        page.wait_for_selector("#screen-dashboard:not(.hidden)")

        # Take screenshot
        page.screenshot(path=".jules/verification/dashboard_visual.png")
        print("Screenshot saved to .jules/verification/dashboard_visual.png")

        browser.close()

if __name__ == "__main__":
    run()
