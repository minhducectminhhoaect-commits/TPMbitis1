from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Mock Chart.js to avoid CDN issues or errors if it fails to load
        page.add_init_script("""
            window.Chart = class {
                constructor() {}
                destroy() {}
            };
        """)

        def handle_route(route):
            request = route.request
            if "script.google.com" in request.url and request.method == "POST":
                try:
                    post_data = request.post_data_json
                    if post_data.get("action") == "get_dashboard":
                        route.fulfill(
                            status=200,
                            content_type="application/json",
                            body='{"data": [{"chuyen": "May 1", "gio_hu": "2023-10-26T10:00:00", "gio_xong": "2023-10-26T11:00:00", "ten_bao_tri": "Tech A"}, {"chuyen": "May 2", "gio_hu": "2023-10-26T12:00:00", "gio_xong": "2023-10-26T13:00:00", "ten_bao_tri": "Tech B"}]}'
                        )
                        return
                except Exception as e:
                    print(f"Error parsing post data: {e}")

            route.continue_()

        page.route("**/*", handle_route)

        # Load the page
        page.goto("file://" + __file__.replace("verify_visual.py", "../../index.html"))

        # Enter Dashboard as guest
        page.get_by_text("Xem Dashboard (Khách)").click()

        # Wait for content
        page.wait_for_selector("#kpi-total")
        page.wait_for_timeout(1000)

        # Take screenshot
        screenshot_path = ".jules/verification/dashboard_visual.png"
        page.screenshot(path=screenshot_path)
        print(f"Screenshot saved to {screenshot_path}")

        browser.close()

if __name__ == "__main__":
    run()
