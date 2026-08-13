from playwright.sync_api import sync_playwright

def launch_browser():
    """Launch a Chromium browser instance."""
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    return playwright, browser

def login(page):
    """Log into saucedemo with standard test credentials."""
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.wait_for_selector(".inventory_list")

if __name__ == "__main__":
    playwright, browser = launch_browser()
    page = browser.new_page()
    page.goto("https://www.saucedemo.com")
    login(page)
    page.wait_for_timeout(2000)
    browser.close()
    playwright.stop()