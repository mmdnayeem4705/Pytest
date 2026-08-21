import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    """Provides a fresh Chrome browser instance per test, and guarantees
    it's closed afterward even if the test fails."""
    options = Options()
    # Uncomment the next line to run headless (no visible browser window):
    # options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)

    yield driver  # test runs here

    driver.quit()  # teardown, runs after every test regardless of pass/fail
