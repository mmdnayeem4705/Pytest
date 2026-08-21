import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def playwright():
    print("\nStarting Playwright")

    with sync_playwright() as p:
        yield p

    print("\nPlaywright finished")


@pytest.fixture
def browser(playwright):
    browser = playwright.chromium.launch(headless=False)

    yield browser

    browser.close()


@pytest.fixture
def page(browser):
    page = browser.new_page()

    yield page

    page.close()