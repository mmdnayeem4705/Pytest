class HomePage:
    """Page Object for the Flipkart landing page (Playwright version).

    Playwright's locators are lazy — page.locator(...) doesn't search the
    DOM until you act on it (.click(), .fill()), and it auto-waits for the
    element to be actionable. This removes most of the explicit
    WebDriverWait boilerplate you'd write in Selenium.
    """

    URL = "https://www.flipkart.com"

    def __init__(self, page):
        self.page = page
        self.search_box = page.get_by_placeholder("Search for products, brands and more")
        self.login_close_button = page.get_by_text("✕", exact=True)

    def load(self):
        self.page.goto(self.URL)
        return self

    def close_login_popup_if_present(self):
        try:
            self.login_close_button.click(timeout=4000)
        except Exception:
            pass
        return self

    def search(self, query):
        self.search_box.fill(query)
        self.search_box.press("Enter")
        return self
