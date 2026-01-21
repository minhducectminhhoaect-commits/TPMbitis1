
import os
from playwright.sync_api import sync_playwright, expect

def test_ux_improvements(page):
    # Mock Chart.js to prevent errors
    page.add_init_script("""
        window.Chart = class {
            constructor() {}
            destroy() {}
        };
    """)

    # Load the file
    cwd = os.getcwd()
    file_path = f"file://{cwd}/index.html"
    page.goto(file_path)

    # 1. Verify Leader Form Inputs
    print("Verifying Leader Form...")
    # Make Leader screen visible
    page.evaluate("document.getElementById('screen-login').classList.add('hidden')")
    page.evaluate("document.getElementById('screen-leader').classList.remove('hidden')")
    # Switch to Tab 1 (just to be sure, though it is default)
    page.evaluate("switchLeaderTab(1)")

    # Select
    select = page.locator("#l-chuyen")
    expect(select).to_have_attribute("aria-label", "Chọn chuyền sản xuất")

    # Input MSTS
    msts = page.locator("#l-msts")
    expect(msts).to_have_attribute("aria-label", "Mã số tài sản")

    # Label for Time
    time_label = page.locator("label[for='l-time']")
    expect(time_label).to_be_visible()
    expect(time_label).to_have_text("Thời điểm hư:")

    page.screenshot(path=".jules/verification/leader_form.png")
    print("Leader Form Verified.")

    # 2. Verify Modal Detail
    print("Verifying Modal Detail...")
    # Make modal visible
    page.evaluate("document.getElementById('modal-detail').classList.remove('hidden')")

    modal = page.locator("#modal-detail")
    expect(modal).to_have_attribute("role", "dialog")
    expect(modal).to_have_attribute("aria-modal", "true")
    expect(modal).to_have_attribute("aria-labelledby", "title-detail")

    title = page.locator("#title-detail")
    expect(title).to_have_id("title-detail")

    # Close button
    close_btn = page.locator("#modal-detail .header button")
    expect(close_btn).to_have_attribute("aria-label", "Đóng")
    expect(close_btn).to_have_text("×") # &times; renders as ×

    page.screenshot(path=".jules/verification/modal_detail.png")
    print("Modal Detail Verified.")

    # Hide it back
    page.evaluate("document.getElementById('modal-detail').classList.add('hidden')")


    # 3. Verify Modal History
    print("Verifying Modal History...")
    page.evaluate("document.getElementById('modal-history').classList.remove('hidden')")

    modal_h = page.locator("#modal-history")
    expect(modal_h).to_have_attribute("role", "dialog")
    expect(modal_h).to_have_attribute("aria-modal", "true")
    expect(modal_h).to_have_attribute("aria-labelledby", "title-history")

    title_h = page.locator("#title-history")
    expect(title_h).to_have_id("title-history")

    # Close button
    close_btn_h = page.locator("#modal-history .header button")
    expect(close_btn_h).to_have_attribute("aria-label", "Đóng")
    expect(close_btn_h).to_have_text("×")

    page.screenshot(path=".jules/verification/modal_history.png")
    print("Modal History Verified.")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            test_ux_improvements(page)
        except Exception as e:
            print(f"Test failed: {e}")
            exit(1)
        finally:
            browser.close()
