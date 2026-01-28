from playwright.sync_api import sync_playwright
import os
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Load index.html
        cwd = os.getcwd()
        file_path = f"file://{cwd}/index.html"
        page.goto(file_path)

        # Simulate Login as Leader
        page.evaluate("""
            currentUser = {role:'leader', fullname:'Leader Test'};
            localStorage.setItem('tpm_user', JSON.stringify(currentUser));
            restoreSession();
        """)

        # Wait for tab 1 to be visible
        page.locator("#l-tab-1").wait_for(state="visible")

        # Screenshot 1: Leader Form
        page.screenshot(path=".jules/verification/leader_form.png")
        print("Captured leader_form.png")

        # Open Modal Detail (Simulate data)
        # We need to mock ticketCache and call viewDetail
        page.evaluate("""
            const t = {id:'t1', rowIndex:1, ma_so:'MS-001', chuyen:'May 1', gio_hu:new Date().toISOString(), status:'Open', nguoi_tao:'User A'};
            cacheTicket(t);
            viewDetail('t1');
        """)

        # Wait for modal to be visible
        page.locator("#modal-detail").wait_for(state="visible")

        # Screenshot 2: Modal Detail
        page.screenshot(path=".jules/verification/modal_detail.png")
        print("Captured modal_detail.png")

        browser.close()

if __name__ == "__main__":
    run()
