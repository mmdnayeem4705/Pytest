from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SearchResultsPage:
    """Page Object for the search results listing page.

    NOTE: Flipkart frequently changes its CSS class names (they look like
    "_4rR01T", "_1AtVbE" etc. and get regenerated on deploys). If these
    locators break, the fix is usually: open dev tools on the live site,
    inspect a product title, and swap the class name / structure below.
    Prefer stable attributes (data-id, aria-label) over generated classes
    when you can find them.
    """

    # Product title elements in the results grid
    PRODUCT_TITLES = (By.CSS_SELECTOR, "div._4rR01T, a.s1Q9rs, div.KzDlHZ")
    RESULTS_CONTAINER = (By.CSS_SELECTOR, "div._1YokD2._3Mn1Gg, div.DOjaWF")
    NO_RESULTS_TEXT = (By.XPATH, "//*[contains(text(),'did not match any products')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_loaded(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.RESULTS_CONTAINER))
            return True
        except Exception:
            return False

    def get_product_titles(self):
        elements = self.driver.find_elements(*self.PRODUCT_TITLES)
        return [el.text for el in elements if el.text.strip()]

    def has_results(self):
        titles = self.get_product_titles()
        no_results = self.driver.find_elements(*self.NO_RESULTS_TEXT)
        return len(titles) > 0 and len(no_results) == 0

    def results_contain_keyword(self, keyword):
        """Checks that at least a portion of returned titles relate to the
        search keyword — an exact 100% match check is too strict since
        Flipkart often shows related/sponsored items too."""
        titles = self.get_product_titles()
        keyword_lower = keyword.lower()
        matching = [t for t in titles if keyword_lower in t.lower()]
        return len(matching) > 0
