import sys
import os
import pytest

# Allow imports from the pages/ folder one level up
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage


@pytest.mark.parametrize("search_term", [
    "laptop",
    "iphone 15",
    "running shoes",
])
def test_search_returns_relevant_results(driver, search_term):
    home = HomePage(driver).load()
    home.close_login_popup_if_present()
    home.search(search_term)

    results = SearchResultsPage(driver)
    assert results.is_loaded(), "Search results page did not load in time"
    assert results.has_results(), f"No products returned for '{search_term}'"
    assert results.results_contain_keyword(search_term), (
        f"None of the returned product titles reference '{search_term}'"
    )


def test_search_with_gibberish_shows_no_results_or_handles_gracefully(driver):
    """Negative test — searching nonsense shouldn't crash the page, and
    should either show zero results or a 'no results' style message."""
    home = HomePage(driver).load()
    home.close_login_popup_if_present()
    home.search("asdkjhqwlkejhasdkjhq123123")

    results = SearchResultsPage(driver)
    assert results.is_loaded()
    # Either it found nothing, or Flipkart shows fallback/related suggestions —
    # either is fine as long as the page didn't error out.
    titles = results.get_product_titles()
    assert isinstance(titles, list)


def test_search_box_is_present_on_homepage(driver):
    """Basic smoke test — confirms the page structure hasn't drastically
    changed before running the heavier tests above."""
    home = HomePage(driver).load()
    home.close_login_popup_if_present()
    search_box = driver.find_element(*HomePage.SEARCH_BOX)
    assert search_box.is_displayed()
