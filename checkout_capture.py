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

def add_item_to_cart(page):
    """Add the first product to the cart and go to checkout."""
    page.click(".btn_inventory")  # clicks "Add to cart" on first item
    page.click(".shopping_cart_link")  # opens the cart
    page.wait_for_selector(".cart_list")
    page.click("#checkout")  # goes to checkout step 1

def capture_screenshot(page, name):
    """Take a screenshot and save it in the screenshots folder."""
    page.screenshot(path=f"screenshots/{name}.png")
    print(f"Saved screenshot: {name}.png")

if __name__ == "__main__":
    playwright, browser = launch_browser()
    page = browser.new_page()
    page.goto("https://www.saucedemo.com")
    login(page)
    capture_screenshot(page, "01_product_list")
    add_item_to_cart(page)
    capture_screenshot(page, "02_checkout_step1")
    browser.close()
    playwright.stop()