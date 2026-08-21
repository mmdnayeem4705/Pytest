class SearchResultsPage:
    """Page Object for the search results listing page (Playwright version).

    Same DOM-instability caveat as the Selenium version: Flipkart's class
    names (_4rR01T, s1Q9rs, etc.) are generated and can change on deploy.
    If these break, re-inspect the live page and update the selector string.
    """

    def __init__(self, page):
        self.page = page
        self.product_titles = page.locator("div._4rR01T, a.s1Q9rs, div.KzDlHZ")
        self.no_results_text = page.get_by_text("did not match any products")

    def is_loaded(self):
        try:
            self.product_titles.first.wait_for(timeout=10000)
            return True
        except Exception:
            # Could legitimately mean zero results — check for the
            # "no results" message before treating this as a failure
            return self.no_results_text.is_visible()

    def get_product_titles(self):
        return self.product_titles.all_text_contents()

    def has_results(self):
        titles = [t for t in self.get_product_titles() if t.strip()]
        return len(titles) > 0 and not self.no_results_text.is_visible()

    def results_contain_keyword(self, keyword):
        titles = self.get_product_titles()
        keyword_lower = keyword.lower()
        matching = [t for t in titles if keyword_lower in t.lower()]
        return len(matching) > 0
