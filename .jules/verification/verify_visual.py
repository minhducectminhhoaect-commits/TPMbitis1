from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Mock response for get_dashboard
        def handle_route(route):
            if "get_dashboard" in str(route.request.post_data):
                route.fulfill(
                    status=200,
                    content_type="application/json",
                    body='{"status":"success", "data": [{"chuyen": "VSM 1", "ma_so": "M1", "gio_hu": "2023-10-27T10:00:00", "gio_xong": "2023-10-27T11:00:00", "gio_chay_lai": "2023-10-27T11:30:00", "ten_bao_tri": "Mr A"}, {"chuyen": "May 1", "ma_so": "M2", "gio_hu": "2023-10-27T12:00:00", "gio_xong": null, "gio_chay_lai": null, "ten_bao_tri": null}]}'
                )
            else:
                route.continue_()

        page.route("**/*", handle_route)

        page.goto("file:///app/index.html")
        page.evaluate("showDashboard(true)")
        page.wait_for_timeout(1000) # Wait for render

        # Screenshot
        page.screenshot(path=".jules/verification/dashboard.png")
        print("Screenshot saved to .jules/verification/dashboard.png")
        browser.close()

if __name__ == "__main__":
    run()
