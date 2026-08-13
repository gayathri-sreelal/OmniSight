from playwright.sync_api import sync_playwright

def launch_browser():
    """Launch a Chromium browser instance."""
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    return playwright, browser

if __name__ == "__main__":
    playwright, browser = launch_browser()
    page = browser.new_page()
    page.goto("https://www.saucedemo.com")
    page.wait_for_timeout(3000)
    browser.close()
    playwright.stop()