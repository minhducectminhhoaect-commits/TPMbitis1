from playwright.sync_api import sync_playwright
import os

CWD = os.getcwd()

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Mock API to prevent real fetch and ensure consistent data for screenshot
        def handle_route(route):
            if "exec" in route.request.url and route.request.method == "POST":
                route.fulfill(
                    status=200,
                    body='{"data": [{"chuyen": "May 1", "ma_so": "M1-01", "gio_hu": "2023-01-01T10:00:00", "gio_xong": "2023-01-01T11:00:00", "ten_bao_tri": "Thuan"}]}',
                    headers={'Content-Type': 'application/json'}
                )
            else:
                route.continue_()

        page.route("**/*", handle_route)

        page.goto(f"file://{CWD}/index.html")

        # Open Dashboard
        page.click("text=Xem Dashboard (Khách)")

        # Wait for chart or element to appear
        page.wait_for_timeout(1000)

        # Screenshot 1: Dashboard loaded
        page.screenshot(path=".jules/verification/dashboard_loaded.png")
        print("Screenshot 1 saved.")

        # Click Filter
        page.click("text=Lọc Dữ Liệu")
        page.wait_for_timeout(500)

        # Screenshot 2: After Filter (Should look same)
        page.screenshot(path=".jules/verification/dashboard_filtered.png")
        print("Screenshot 2 saved.")

        browser.close()

if __name__ == "__main__":
    run()
