from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    """Page Object for the Flipkart landing page."""

    URL = "https://www.flipkart.com"

    # Locators — kept in one place so DOM changes only need one edit
    SEARCH_BOX = (By.NAME, "q")
    LOGIN_CLOSE_BUTTON = (By.XPATH, "//button[contains(text(),'✕')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def load(self):
        self.driver.get(self.URL)
        return self

    def close_login_popup_if_present(self):
        """Flipkart shows a login modal on load — dismiss it if it appears.
        Wrapped in try/except because it doesn't always show up (e.g. if
        already logged in via saved session), and we don't want that to
        fail the test."""
        try:
            close_btn = WebDriverWait(self.driver, 4).until(
                EC.element_to_be_clickable(self.LOGIN_CLOSE_BUTTON)
            )
            close_btn.click()
        except Exception:
            pass
        return self

    def search(self, query):
        search_box = self.wait.until(
            EC.presence_of_element_located(self.SEARCH_BOX)
        )
        search_box.clear()
        search_box.send_keys(query)
        search_box.submit()
        return self
