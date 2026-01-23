import os
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Mock Dashboard Data
        def handle_route(route):
            if "script.google.com" in route.request.url:
                 route.fulfill(json={"data": [
                     {"chuyen": "VSM 1", "gio_hu": "2023-10-26T10:00:00.000Z", "gio_chay_lai": "2023-10-26T12:00:00.000Z", "ma_so": "M1", "ten_bao_tri": "Tech A"},
                     {"chuyen": "VSM 2", "gio_hu": "2023-10-26T11:00:00.000Z", "gio_xong": "2023-10-26T11:30:00.000Z", "ma_so": "M2", "ten_bao_tri": "Tech B"},
                     {"chuyen": "VSM 1", "gio_hu": "2023-10-26T13:00:00.000Z", "ma_so": "M3"}
                 ]})
            else:
                route.continue_()

        page.route("**/*", handle_route)

        # Mock Chart.js to ensure no crash if CDN fails (though we want it to work if possible)
        # We'll just let it load naturally, but if it fails, we might see empty charts.
        # Actually, let's inject a dummy Chart class just in case, but after page load or via init script
        page.add_init_script("""
            if (!window.Chart) {
                window.Chart = class {
                    constructor(ctx, config) {
                        this.ctx = ctx;
                        this.config = config;
                        // Draw a placeholder
                        ctx.fillStyle = '#ddd';
                        ctx.fillRect(0, 0, 300, 150);
                        ctx.fillStyle = 'black';
                        ctx.fillText('Chart Placeholder', 10, 50);
                    }
                    destroy() {}
                };
            }
        """)

        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # Open Dashboard
        page.click("text=Xem Dashboard (Khách)")

        # Wait for rendering
        page.wait_for_timeout(2000)

        # Take screenshot
        page.screenshot(path=".jules/verification/dashboard.png")
        print("Screenshot saved to .jules/verification/dashboard.png")

        browser.close()

if __name__ == "__main__":
    run()
