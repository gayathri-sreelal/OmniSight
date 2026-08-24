# OmniSight - Headless Navigator Module
# Captures responsive screenshots for downstream VLM visual bug analysis
from playwright.sync_api import sync_playwright

VIEWPORTS = {
    "desktop": {"width": 1440, "height": 900},
    "mobile": {"width": 375, "height": 667},
}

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

def add_item_to_cart(page):
    """Add the first product to the cart and go to checkout."""
    page.click(".btn_inventory")
    page.click(".shopping_cart_link")
    page.wait_for_selector(".cart_list")
    page.click("#checkout")

def capture_screenshot(page, name):
    """Take a screenshot and save it in the screenshots folder."""
    try:
        page.screenshot(path=f"screenshots/{name}.png")
        print(f"Saved screenshot: {name}.png")
    except Exception as e:
        print(f"Failed to save screenshot {name}: {e}")

def run_flow_for_viewport(browser, viewport_name, viewport_size):
    """Run the full login + checkout flow at a given screen size."""
    page = browser.new_page(viewport=viewport_size)
    page.goto("https://www.saucedemo.com")
    login(page)
    capture_screenshot(page, f"01_product_list_{viewport_name}")
    add_item_to_cart(page)
    capture_screenshot(page, f"02_checkout_step1_{viewport_name}")
    page.close()

if __name__ == "__main__":
    playwright, browser = launch_browser()
    for name, size in VIEWPORTS.items():
        run_flow_for_viewport(browser, name, size)
    browser.close()
    playwright.stop()