import sys
import os
import pytest

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage


@pytest.mark.parametrize("search_term", [
    "laptop",
    "iphone 15",
    "running shoes",
])
def test_search_returns_relevant_results(page, search_term):
    home = HomePage(page).load()
    home.close_login_popup_if_present()
    home.search(search_term)

    results = SearchResultsPage(page)
    assert results.is_loaded(), "Search results page did not load in time"
    assert results.has_results(), f"No products returned for '{search_term}'"
    assert results.results_contain_keyword(search_term), (
        f"None of the returned product titles reference '{search_term}'"
    )


def test_search_with_gibberish_shows_no_results_or_handles_gracefully(page):
    home = HomePage(page).load()
    home.close_login_popup_if_present()
    home.search("asdkjhqwlkejhasdkjhq123123")

    results = SearchResultsPage(page)
    assert results.is_loaded()
    titles = results.get_product_titles()
    assert isinstance(titles, list)


def test_search_box_is_present_on_homepage(page):
    home = HomePage(page).load()
    home.close_login_popup_if_present()
    assert home.search_box.is_visible()
