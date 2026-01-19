
import os
import json
from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()

    # Mock Chart.js
    page.add_init_script("""
        window.Chart = class {
            constructor(ctx, config) {
                console.log('Mock Chart created');
            }
            destroy() {}
        };
    """)

    # Mock API
    def handle_route(route):
        request = route.request
        if "script.google.com" in request.url:
            print(f"Intercepted API call: {request.url}")
            # Mock dashboard data
            # 1 hour downtime for May 1
            # 2 hours downtime for May 2
            # Total 3 hours.
            # May 1: MTTR 30 min (0.5h)
            # May 2: MTTR 60 min (1h)
            # Avg MTTR: (30+60)/2 = 45 min
            data = [
                {"chuyen": "May 1", "ten_bao_tri": "Tho 1", "gio_hu": "2023-10-26T08:00:00.000Z", "gio_chay_lai": "2023-10-26T09:00:00.000Z", "gio_xong": "2023-10-26T08:30:00.000Z"},
                {"chuyen": "May 2", "ten_bao_tri": "Tho 2", "gio_hu": "2023-10-26T10:00:00.000Z", "gio_chay_lai": "2023-10-26T12:00:00.000Z", "gio_xong": "2023-10-26T11:00:00.000Z"}
            ]
            route.fulfill(
                status=200,
                content_type="application/json",
                body=json.dumps({"action": "get_dashboard", "data": data})
            )
        else:
            route.continue_()

    page.route("**/exec", handle_route)

    # Load page
    cwd = os.getcwd()
    page.goto(f"file://{cwd}/index.html")

    # Click "Xem Dashboard (Khách)"
    page.click("text=Xem Dashboard (Khách)")

    # Wait for dashboard to appear
    page.wait_for_selector("#screen-dashboard:not(.hidden)")

    # Wait for data to populate (check KPI)
    # Total tickets: 2
    page.wait_for_function("document.getElementById('kpi-total').innerText === '2'")

    # Check other KPIs
    kpi_dt = page.inner_text("#kpi-dt")
    kpi_mttr = page.inner_text("#kpi-mttr")

    print(f"KPI Total: {page.inner_text('#kpi-total')}")
    print(f"KPI Downtime: {kpi_dt}")
    print(f"KPI MTTR: {kpi_mttr}")

    # Downtime should be 3.0
    # MTTR should be 45

    if kpi_dt != "3.0":
        print("ERROR: KPI Downtime incorrect")
    if kpi_mttr != "45":
        print("ERROR: KPI MTTR incorrect")

    # Take screenshot
    page.screenshot(path=".jules/verification/dashboard.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
