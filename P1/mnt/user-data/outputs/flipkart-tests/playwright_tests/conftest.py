import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page():
    """Provides a fresh browser page per test. Requires the
    pytest-playwright plugin OR manual playwright setup like below —
    this version does it manually so you can see what the plugin
    normally hides from you."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # set True for CI/headless
        context = browser.new_context()
        page = context.new_page()

        yield page  # test runs here

        context.close()
        browser.close()
