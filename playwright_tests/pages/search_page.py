class SearchPage:

    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.goto("https://www.flipkart.com")

    def search(self, product):
        search_box = self.page.locator("input[name='q']")
        search_box.fill(product)
        search_box.press("Enter")