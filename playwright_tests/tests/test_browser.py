def test_open_browser(page):
    page.goto("https://example.com")

    assert "Example Domain" in page.title()