import pytest

from pages.search_page import SearchPage


@pytest.mark.parametrize(
    "product",
    [
        "laptop",
        "mobile",
        "headphones"
    ]
)
def test_search_product(page, product):

    search_page = SearchPage(page)

    search_page.open()

    search_page.search(product)

    assert page.url != ""