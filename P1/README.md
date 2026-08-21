# Flipkart Search Tests — Selenium & Playwright

Two parallel test suites testing the same thing (search on Flipkart) — one
with Selenium, one with Playwright — so you can compare the two frameworks
directly.

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

pip install -r requirements.txt

# Selenium: needs a chromedriver matching your installed Chrome version.
# Easiest fix — Selenium 4.6+ auto-manages this for you, no manual download needed.

# Playwright: needs to download its own browser binaries once:
playwright install chromium
```

## Running the tests

```bash
# Selenium suite
cd selenium_tests
pytest tests/ -v

# Playwright suite
cd playwright_tests
pytest tests/ -v
```

Run a single test:
```bash
pytest tests/test_search.py::test_search_box_is_present_on_homepage -v
```

Run with HTML report:
```bash
pip install pytest-html
pytest tests/ -v --html=report.html
```

## Important notes

1. **Don't install `pytest-playwright`** alongside this project's manual
   `conftest.py` — that plugin provides its own `page` fixture and will
   conflict with the one written here. Pick one approach. (The plugin is
   actually the more common real-world choice — this project sets things
   up manually so the fixture mechanics are visible rather than hidden.)

2. **Flipkart's DOM changes often.** The CSS selectors in
   `search_results_page.py` (`_4rR01T`, `s1Q9rs`, etc.) are Flipkart's
   auto-generated class names and can break on any deploy on their end.
   If a test suddenly fails on `has_results()`, open Chrome DevTools on
   the live search page, inspect a product title element, and update the
   selector.

3. **Login popup.** Flipkart shows a login modal on most page loads —
   both `HomePage` classes try to close it and swallow the exception if
   it isn't there, since it doesn't always appear.

4. **Headless mode.** Both suites default to a visible browser so you can
   watch what's happening while learning. Flip to headless once you trust
   the suite (uncomment the line in each `conftest.py`).

## What's demonstrated here

- Page Object Model (POM) in both frameworks
- pytest fixtures with proper setup/teardown (`yield`)
- `@pytest.mark.parametrize` for data-driven testing across multiple search terms
- Explicit waits (Selenium `WebDriverWait`) vs Playwright's built-in auto-waiting
- Negative test case (nonsense search term shouldn't break the page)
- A basic smoke test that runs before the heavier assertions, so you fail
  fast on a broken locator instead of chasing confusing downstream errors
