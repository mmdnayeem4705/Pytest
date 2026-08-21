PYTEST + PLAYWRIGHT COMPLETE LEARNING README
==============================================

Project: Python_pp
Main practice folders discussed:
- P1  -> Selenium-related practice
- P3  -> Pytest practice
- playwright_tests -> Playwright + Pytest practice

Environment discussed:
- Windows
- Python 3.13.5
- Pytest
- Playwright 1.61.0
- Chromium

This README is a complete study/reference guide based on what we learned in this chat.
It covers the Pytest concepts practiced so far, the errors encountered and fixed,
Pytest fixtures, parametrization, markers, skip/xfail, pytest.ini, lifecycle,
hooks, session, collection, execution, reporting, plugins, and the next
Playwright project.


============================================================
1. WHAT IS PYTEST?
============================================================

Pytest is a Python testing framework used to create and execute automated tests.

Instead of manually running a program and checking the result, we write test
functions containing assertions.

Example:

    def add(a, b):
        return a + b


    def test_add():
        assert add(2, 3) == 5

Run:

    pytest

Pytest finds the test and executes it.


============================================================
2. BASIC PYTEST COMMANDS
============================================================

Run all tests:

    pytest

Verbose mode:

    pytest -v

Quiet mode:

    pytest -q

Show print() output:

    pytest -s

Combine:

    pytest -s -q

Important:
Use lowercase -s and -q.

Correct:

    pytest -s -q

Not:

    pytest -S -Q


Run a particular file:

    pytest test_users.py

Run a particular directory:

    pytest tests/

Run a particular test:

    pytest test_users.py::test_user_added

Run tests matching a keyword:

    pytest -k user

Run tests using a marker:

    pytest -m smoke


============================================================
3. ASSERTIONS
============================================================

Assertions verify that the actual result matches the expected result.

Examples:

    assert 2 + 3 == 5

    assert username in users

    assert users[username] == password

    assert response.status_code == 200

    assert value != expected

If the assertion is true:
    PASSED

If the assertion is false:
    FAILED


============================================================
4. TEST FILE AND TEST FUNCTION NAMING
============================================================

Pytest commonly discovers files named:

    test_*.py

or:

    *_test.py

Test functions normally start with:

    test_

Example:

    test_login()
    test_search()
    test_user_added()

Example project:

    P3/
    |
    +-- conftest.py
    +-- users.py
    +-- test_users.py


============================================================
5. PYTEST FIXTURES
============================================================

A fixture prepares data, objects, or resources required by tests.

Basic example:

    import pytest


    @pytest.fixture
    def user_data():
        return "nayeem", "testpass"


    def test_user(user_data):
        username, password = user_data

        assert username == "nayeem"
        assert password == "testpass"

Think of a fixture as:

    "Prepare something for my test."


============================================================
6. FIXTURE SETUP AND TEARDOWN USING yield
============================================================

A fixture can prepare something before the test and clean it afterward.

Example:

    @pytest.fixture
    def user_data():
        username = "nayeem"
        password = "testpass"

        add_user(username, password)

        yield username, password

        remove_user(username)

Everything before yield is setup.

The value after yield is provided to the test.

Everything after yield is teardown.

Flow:

    Fixture setup
         |
         v
    yield data
         |
         v
    Test executes
         |
         v
    Fixture teardown


============================================================
7. FIXTURE SCOPES
============================================================

Fixtures can have different scopes.

Common scopes:

    function
    class
    module
    session

Default scope:

    function

Example:

    @pytest.fixture
    def data():
        pass

This normally runs for each test that uses it.

Session scope:

    @pytest.fixture(scope="session")
    def browser():
        pass

This can be used to create something once for the entire Pytest session.

For the Playwright project we used a session-scoped Playwright object.

Important idea:

    function
        -> per test

    session
        -> once for the test run


============================================================
8. conftest.py
============================================================

conftest.py is a special Pytest file used to define fixtures, hooks and
configuration that can be automatically available to tests in its scope.

Example:

    conftest.py
    test_users.py

A fixture in conftest.py can be used by test functions without importing
the fixture directly.

Example:

    # conftest.py

    @pytest.fixture
    def user_data():
        return "nayeem", "testpass"


    # test_users.py

    def test_user(user_data):
        username, password = user_data
        assert username == "nayeem"


============================================================
9. USERS EXERCISE
============================================================

We created a simple users.py concept using a dictionary.

Correct basic implementation:

    users = {}


    def add_user(username, password):
        users[username] = password


    def remove_user(username):
        users.pop(username, None)

Then tests can verify:

    assert username in users
    assert users[username] == password

A major lesson was that a function name must match the name being imported.

Wrong mismatch:

    from users import add_user

while defining:

    def add_users(...):

Correct:

    from users import add_user

and:

    def add_user(...):


============================================================
10. PYTEST PARAMETRIZATION
============================================================

Parametrization allows the same test to run with different input values.

Example:

    import pytest


    @pytest.mark.parametrize(
        "username, password",
        [
            ("nayeem", "pass123"),
            ("bob", "secure456")
        ]
    )
    def test_multiple_users_added(username, password):
        assert username != ""
        assert password != ""

The same test runs for both sets of data.

Concept:

    One test
       |
       +-- nayeem / pass123
       |
       +-- bob / secure456

This avoids writing duplicate test functions.


============================================================
11. MARKERS
============================================================

A marker is a label/tag attached to a test.

Example:

    @pytest.mark.smoke
    def test_login():
        assert True

Run only smoke tests:

    pytest -m smoke

Another example:

    @pytest.mark.regression
    def test_payment():
        assert True

Run:

    pytest -m regression

Markers are useful when a project contains many tests and we want to select
only a particular category.

Examples of possible categories:

    smoke
    regression
    slow
    api
    ui

IMPORTANT:
Custom markers should be registered in pytest.ini to avoid unknown-marker
warnings.


============================================================
12. pytest.ini
============================================================

pytest.ini is a configuration file for Pytest.

Example:

    [pytest]
    markers =
        smoke: smoke tests
        regression: regression tests
        slow: slow tests

Then:

    @pytest.mark.smoke
    def test_login():
        pass

Run:

    pytest -m smoke

pytest.ini can also be used to configure test discovery and default Pytest
options.


============================================================
13. SKIP TESTS
============================================================

Sometimes a test should not run.

Use:

    @pytest.mark.skip(reason="Not ready")
    def test_something():
        pass

The result will be:

    SKIPPED

A conditional skip can also be used.

Example concept:

    @pytest.mark.skipif(condition, reason="...")
    def test_something():
        pass

This is useful when a test depends on an operating system, environment,
feature, browser, or other condition.


============================================================
14. PLATFORM-SPECIFIC TEST
============================================================

We encountered a Windows-related test failure.

A test expected the current platform to be different from Windows, but the
machine was Windows, resulting in:

    AssertionError: assert 'win32' != 'win32'

The lesson was that tests depending on the operating system should use an
appropriate skip condition.

Example:

    import sys
    import pytest


    @pytest.mark.skipif(
        sys.platform == "win32",
        reason="Not applicable on Windows"
    )
    def test_non_windows():
        pass

This prevents an intentionally incompatible test from failing.


============================================================
15. XFAIL / EXPECTED FAILURE
============================================================

Sometimes we know a test is expected to fail.

Use:

    @pytest.mark.xfail
    def test_known_bug():
        assert False

Pytest reports it as:

    XFAIL

XFAIL means:

    "This test is expected to fail."

This is different from SKIP.

SKIP:
    Do not run this test.

XFAIL:
    Run it, but failure is expected.


============================================================
16. MARKER VS PARAMETRIZE VS FIXTURE
============================================================

These three concepts are easy to confuse.

FIXTURE:

    Prepares data/resources for a test.

Example:

    @pytest.fixture
    def user_data():
        return "nayeem", "testpass"


PARAMETRIZE:

    Runs the same test with different input data.

Example:

    @pytest.mark.parametrize(
        "username",
        ["nayeem", "bob"]
    )


MARKER:

    Labels/categorizes a test.

Example:

    @pytest.mark.smoke

Simple memory:

    Fixture      = prepare
    Parametrize  = repeat with different data
    Marker       = label


============================================================
17. PYTEST SESSION
============================================================

A Pytest session represents one complete execution of Pytest.

Example:

    pytest

starts a session.

During that session Pytest can:

    start
      |
      v
    collect tests
      |
      v
    execute tests
      |
      v
    report results
      |
      v
    finish session

A session-scoped fixture can be created once for the session.


============================================================
18. PYTEST COLLECTION
============================================================

Collection is when Pytest discovers and prepares tests.

Example:

    tests/
        test_login.py
        test_search.py

Pytest finds test files and test functions.

Output might contain:

    collected 4 items

We used the collection hook:

    pytest_collection_modifyitems

Example:

    def pytest_collection_modifyitems(session, config, items):
        print("Collected:", len(items))

It can also inspect or modify the collected test items.


============================================================
19. PYTEST EXECUTION
============================================================

After collection, Pytest executes the collected tests.

Conceptual flow:

    Fixture setup
        |
        v
    Test function
        |
        v
    Assertion
        |
        v
    Fixture teardown

Each test gets a result such as:

    PASSED
    FAILED
    SKIPPED
    XFAIL
    XPASS


============================================================
20. PYTEST REPORTING
============================================================

Reporting is how Pytest provides the result of test execution.

Example:

    4 passed
    2 skipped
    1 xfailed

Pytest also exposes hooks that allow us to customize reporting behavior.

One useful hook is:

    pytest_runtest_makereport

It can be used to inspect the report generated for a test.


============================================================
21. PYTEST HOOKS
============================================================

Hooks are special functions that Pytest calls at specific points in its
lifecycle.

Think:

    Pytest reaches a lifecycle event
             |
             v
          HOOK
             |
             v
       Our custom code
             |
             v
       Pytest continues


Important hooks learned:

    pytest_sessionstart(session)

Runs when the test session starts.

Example:

    def pytest_sessionstart(session):
        print("SESSION START")


    pytest_sessionfinish(session, exitstatus)

Runs when the session finishes.

Example:

    def pytest_sessionfinish(session, exitstatus):
        print("SESSION FINISH")
        print("Exit status:", exitstatus)


Collection hook:

    pytest_collection_modifyitems(session, config, items)

Can inspect or modify collected test items.


Reporting hook:

    pytest_runtest_makereport(item, call)

Can be used to inspect test reports and perform actions based on the result.


============================================================
22. PYTEST LIFECYCLE
============================================================

The overall concept learned:

    pytest command
         |
         v
    SESSION START
         |
         v
    CONFIGURATION
         |
         v
    COLLECTION
         |
         v
    TEST SETUP / FIXTURES
         |
         v
    TEST EXECUTION
         |
         v
    REPORTING
         |
         v
    FIXTURE TEARDOWN
         |
         v
    SESSION FINISH


A simplified mental model:

    SESSION
       |
       v
    COLLECTION
       |
       v
    EXECUTION
       |
       v
    REPORTING
       |
       v
    FINISH


============================================================
23. PYTEST PLUGINS
============================================================

A Pytest plugin is an extension that adds functionality to Pytest.

Plugins can provide:

    - fixtures
    - hooks
    - command-line options
    - reporting
    - integrations
    - configuration
    - additional functionality


IMPORTANT CONCEPT:

Pytest itself has a plugin architecture.

Many Pytest features can be extended through plugins.

Examples of commonly used plugins include:

    pytest-html
        -> HTML test reports

    pytest-cov
        -> code coverage

    pytest-xdist
        -> parallel test execution

    pytest-playwright
        -> Playwright integration and browser/page fixtures


============================================================
24. PLUGIN VS conftest.py
============================================================

A useful distinction:

conftest.py:
    Project-specific Pytest configuration, fixtures and hooks.

Plugin:
    Reusable extension that can be used across projects.

Example:

    conftest.py
        -> your project's page fixture

Plugin:
    pytest-playwright
        -> provides Playwright-related Pytest functionality


============================================================
25. pytest-playwright PLUGIN
============================================================

There is a plugin called pytest-playwright that integrates Playwright with
Pytest.

It can provide browser/page fixtures and Playwright-specific functionality.

However, in this learning project we intentionally used a MANUAL Playwright
fixture so that the fixture mechanism is visible and understandable.

Manual approach:

    @pytest.fixture
    def page(browser):
        page = browser.new_page()
        yield page
        page.close()

This teaches what is happening internally instead of hiding the browser
creation behind a plugin.

IMPORTANT:
Do not mix the manual page fixture with another plugin that provides a
fixture with the same purpose unless you understand how they interact.

For this learning project:

    Manual conftest.py
        +
    Playwright Python library

is enough.


============================================================
26. WHY PLUGINS ARE IMPORTANT
============================================================

Without plugins, we might have to implement many features ourselves.

For example, generating an HTML report manually would require additional
code.

With:

    pytest-html

we can use the plugin's reporting functionality.

With:

    pytest-cov

we can measure code coverage.

With:

    pytest-xdist

we can run tests in parallel.

Plugins make Pytest more powerful and reusable.


============================================================
27. SELENIUM VS PLAYWRIGHT
============================================================

The project goal is to test the same functionality using Selenium and
Playwright so the APIs can be compared directly.

SELENIUM:

    driver.get(url)

    driver.find_element(By.NAME, "q")

    search_box.send_keys("laptop")

    search_box.send_keys(Keys.ENTER)


PLAYWRIGHT:

    page.goto(url)

    page.locator("input[name='q']")

    search_box.fill("laptop")

    search_box.press("Enter")


Conceptual comparison:

    Selenium:
        driver
        WebDriver
        find_element()
        send_keys()

    Playwright:
        browser
        page
        locator()
        fill()
        press()


Both can be used with:

    Pytest
    fixtures
    parametrization
    Page Object Model
    assertions
    test suites


============================================================
28. PAGE OBJECT MODEL (POM)
============================================================

Page Object Model is a design pattern used in UI automation.

Instead of putting all browser interaction directly inside test functions,
we create classes representing pages/components.

Example:

    class SearchPage:

        def __init__(self, page):
            self.page = page

        def open(self):
            self.page.goto("https://www.flipkart.com")

        def search(self, product):
            search_box = self.page.locator("input[name='q']")
            search_box.fill(product)
            search_box.press("Enter")


Then the test becomes:

    def test_search_product(page):
        search_page = SearchPage(page)

        search_page.open()
        search_page.search("laptop")

Benefits:

    - cleaner tests
    - reusable page actions
    - easier maintenance
    - selectors are centralized
    - better separation of test logic and browser logic


============================================================
29. PLAYWRIGHT PROJECT STRUCTURE
============================================================

The project we planned:

    Python_pp/
    |
    +-- P1/
    |     Selenium practice
    |
    +-- P3/
    |     Pytest practice
    |
    +-- playwright_tests/
          |
          +-- pages/
          |     search_page.py
          |
          +-- tests/
          |     test_browser.py
          |     test_search.py
          |
          +-- screenshots/
          |
          +-- conftest.py
          |
          +-- pytest.ini       (optional)


============================================================
30. PLAYWRIGHT INSTALLATION
============================================================

The machine had an old/broken pip launcher pointing to Python 3.14:

    C:\Users\SINGAPORE\AppData\Local\Programs\Python\Python314\...

That Python path was no longer available.

The working Python was:

    C:\Python313\python.exe

Python version:

    Python 3.13.5


Therefore, instead of:

    pip install playwright

we used:

    C:\Python313\python.exe -m pip install playwright

Playwright was already installed:

    Playwright 1.61.0


To install Chromium:

    C:\Python313\python.exe -m playwright install chromium


To verify Playwright:

    C:\Python313\python.exe -m playwright --version


To verify the Python import:

    C:\Python313\python.exe -c "import playwright; print('Playwright is working')"


IMPORTANT:
The standalone "pip" command is broken because it points to the old
Python 3.14 installation.

For now use:

    C:\Python313\python.exe -m pip

and:

    C:\Python313\python.exe -m pytest


============================================================
31. MANUAL PLAYWRIGHT FIXTURE
============================================================

The planned conftest.py:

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


Fixture dependency:

    test
      |
      v
    page
      |
      v
    browser
      |
      v
    playwright


============================================================
32. FIRST PLAYWRIGHT TEST
============================================================

Before using Flipkart, we planned to test Playwright with a stable/simple
website.

tests/test_browser.py:

    def test_open_browser(page):

        page.goto("https://example.com")

        assert "Example Domain" in page.title()


Run:

    C:\Python313\python.exe -m pytest -v


Why use this first?

Because it separates framework/setup problems from website-specific problems.

If example.com works, then:

    Python
    Pytest
    Playwright
    Chromium
    fixtures
    browser creation

are working.


============================================================
33. PLAYWRIGHT PARAMETRIZATION
============================================================

Example:

    import pytest


    @pytest.mark.parametrize(
        "url",
        [
            "https://example.com",
            "https://playwright.dev"
        ]
    )
    def test_open_browser(page, url):

        page.goto(url)

        assert page.title() != ""


The test runs twice.

Parametrization is useful for search tests:

    @pytest.mark.parametrize(
        "product",
        [
            "laptop",
            "mobile",
            "headphones"
        ]
    )


============================================================
34. FLIPKART SEARCH PROJECT
============================================================

The planned project tests product search on Flipkart.

Basic flow:

    Open Flipkart
        |
        v
    Enter search product
        |
        v
    Press Enter
        |
        v
    Verify search/results page


Possible Page Object:

    class SearchPage:

        def __init__(self, page):
            self.page = page

        def open(self):
            self.page.goto("https://www.flipkart.com")

        def search(self, product):
            search_box = self.page.locator("input[name='q']")
            search_box.fill(product)
            search_box.press("Enter")


Test:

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


IMPORTANT:
Flipkart's DOM and selectors can change. If a selector stops working,
inspect the current page and update the selector. A failure caused by a
changed website selector is different from a Playwright installation failure.


============================================================
35. PLAYWRIGHT FAILURE SCREENSHOTS
============================================================

One planned advanced feature is automatically taking a screenshot when a
test fails.

The Pytest hook can inspect the test report.

Concept:

    TEST
      |
      v
    FAILED
      |
      v
    pytest_runtest_makereport
      |
      v
    page.screenshot()
      |
      v
    screenshots/


Example concept:

    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_makereport(item, call):

        outcome = yield
        report = outcome.get_result()

        if report.when == "call" and report.failed:
            page = item.funcargs.get("page")

            if page:
                page.screenshot(
                    path=f"screenshots/{item.name}.png"
                )

This is an example of combining:
    Pytest hooks
    Pytest reporting
    Playwright


============================================================
36. PYTEST OUTPUT WE OBSERVED
============================================================

During the practice we encountered successful results such as:

    2 passed

Later:

    4 passed

And eventually a larger suite result:

    8 passed, 2 skipped, 1 xfailed

We also saw marker selection output similar to:

    collected 4 items / 2 deselected / 2 selected

    2 passed, 2 deselected

Meaning:
    4 tests existed,
    2 matched the selected marker,
    2 were deselected,
    and the selected tests passed.


============================================================
37. COMMON ERRORS WE FIXED
============================================================

ERROR 1: Missing colon

Wrong:

    def add_user(username)

Correct:

    def add_user(username):

Python function definitions require a colon.


ERROR 2: IndentationError

Wrong:

    def add_user(username, password):


    def user():

There was no indented function body.

Correct temporary body:

    def add_user(username, password):
        pass


The pass statement provides a valid empty body.


ERROR 3: Function name mismatch

Imported:

    add_user
    user
    remove_user

But code defined:

    add_users
    users
    remove_users

Names must match.

Correct:

    add_user
    user/remove depending on the intended design
    remove_user

In the final users example, "users" was a dictionary:

    users = {}


ERROR 4: pytest is not defined

The code used:

    @pytest.mark.parametrize(...)

but did not have:

    import pytest

Fix:

    import pytest


ERROR 5: Broken pip launcher

Error:

    Fatal error in launcher:
    Unable to create process using Python314...

Cause:
The pip launcher pointed to a missing Python 3.14 installation.

Fix:
Use the working Python 3.13 directly:

    C:\Python313\python.exe -m pip ...


ERROR 6: Windows platform test failed

A test asserted:

    assert 'win32' != 'win32'

But the machine was Windows, so it failed.

Lesson:
Use skipif for tests that do not apply to the current operating system.


ERROR 7: Wrong test filename

A command used an incorrect filename.

The actual file was:

    test_simple.py

Therefore the command must reference:

    pytest -v -m grouptwo test_simple.py


ERROR 8: Syntax error in parametrize

A parametrization decorator was missing a closing parenthesis.

Lesson:
Check brackets/parentheses carefully when writing decorators.


============================================================
38. TEST STATUS TERMS
============================================================

PASSED
    Test completed successfully.

FAILED
    Test ran but an assertion or other error failed.

SKIPPED
    Test was intentionally not executed.

XFAIL
    Test was expected to fail.

XPASS
    Test was expected to fail but unexpectedly passed.

ERROR
    Pytest encountered an error during setup, collection, import, etc.


============================================================
39. DESELECTED TESTS
============================================================

When running marker selection, Pytest can report:

    collected 4 items / 2 deselected / 2 selected

Deselected means those tests were discovered but were not selected for this
particular run.

Example:

    pytest -m smoke

If only smoke tests are selected, other collected tests may be deselected.


============================================================
40. PYTEST + PLAYWRIGHT ARCHITECTURE
============================================================

The planned architecture is:

    Pytest
       |
       +-- Fixtures
       |
       +-- Parametrization
       |
       +-- Markers
       |
       +-- Hooks
       |
       +-- Reporting
       |
       +-- Plugins
       |
       v
    Playwright
       |
       +-- Browser
       +-- Page
       +-- Locator
       +-- Actions
       |
       v
    Page Object Model
       |
       v
    Tests
       |
       v
    Assertions


============================================================
41. COMPLETE LEARNING FLOW
============================================================

The learning path followed in this chat:

    1. Install Python
    2. Understand Pytest
    3. Run Pytest commands
    4. Write basic tests
    5. Use assertions
    6. Create fixtures
    7. Use yield for teardown
    8. Understand fixture scopes
    9. Use conftest.py
    10. Use parametrization
    11. Use markers
    12. Configure pytest.ini
    13. Use skip
    14. Use skipif
    15. Use xfail
    16. Understand collection
    17. Understand execution
    18. Understand reporting
    19. Learn session
    20. Learn hooks
    21. Learn plugins
    22. Compare Selenium and Playwright
    23. Install Playwright
    24. Install Chromium
    25. Create Playwright fixtures
    26. Build a Page Object Model
    27. Parametrize Playwright tests
    28. Test browser navigation
    29. Build Flipkart search automation
    30. Add failure screenshots


============================================================
42. SIMPLE INTERVIEW DEFINITIONS
============================================================

What is Pytest?

    Pytest is a Python testing framework used to write and execute
    automated tests.

What is a fixture?

    A fixture provides setup data or resources required by tests and can
    also perform teardown.

What is parametrization?

    Parametrization runs the same test with different input values.

What is a marker?

    A marker categorizes a test and allows selective test execution.

What is conftest.py?

    conftest.py is a special Pytest configuration file used for shared
    fixtures, hooks and test configuration.

What is a hook?

    A hook is a special Pytest function that runs at a specific point in
    the Pytest lifecycle.

What is collection?

    Collection is the process of discovering tests before execution.

What is a session?

    A session represents one complete Pytest run.

What is XFAIL?

    XFAIL marks a test that is expected to fail.

What is a plugin?

    A plugin extends Pytest with reusable features such as fixtures,
    hooks, reporting, coverage or parallel execution.

What is Page Object Model?

    POM is a design pattern that separates page/browser actions from test
    logic using page classes.

What is Playwright?

    Playwright is a browser automation library that can automate modern
    browsers such as Chromium, Firefox and WebKit.


============================================================
43. MOST IMPORTANT THINGS TO REMEMBER
============================================================

Remember these six lines:

    Fixture      -> Prepare resources/data
    Parametrize  -> Same test, different data
    Marker       -> Label/select tests
    Hook         -> Run custom code at lifecycle events
    Plugin       -> Extend Pytest
    POM          -> Separate UI actions from test logic


Remember the lifecycle:

    SESSION
       |
       v
    COLLECTION
       |
       v
    EXECUTION
       |
       v
    REPORTING
       |
       v
    SESSION FINISH


Remember the Playwright fixture chain:

    Playwright
       |
       v
    Browser
       |
       v
    Page
       |
       v
    Test


============================================================
44. NEXT STEPS
============================================================

Recommended order from here:

    STEP 1
        Verify Playwright version.

    STEP 2
        Verify Chromium installation.

    STEP 3
        Create manual Playwright fixtures.

    STEP 4
        Run example.com browser test.

    STEP 5
        Add session hooks.

    STEP 6
        Add collection hook.

    STEP 7
        Learn execution/reporting hooks.

    STEP 8
        Add parametrized Playwright tests.

    STEP 9
        Create Page Object Model.

    STEP 10
        Automate Flipkart search.

    STEP 11
        Add failure screenshots.

    STEP 12
        Add markers.

    STEP 13
        Add pytest.ini.

    STEP 14
        Learn Pytest plugins.

    STEP 15
        Compare Selenium and Playwright side by side.

    STEP 16
        Add HTML reporting / coverage / parallel execution as advanced
        topics.


============================================================
45. COMMAND CHEAT SHEET
============================================================

Basic:

    pytest

Verbose:

    pytest -v

Quiet:

    pytest -q

Show print output:

    pytest -s

Verbose + print:

    pytest -s -v

Run a file:

    pytest test_users.py

Run a directory:

    pytest tests/

Run a specific test:

    pytest test_users.py::test_user_added

Run by keyword:

    pytest -k user

Run by marker:

    pytest -m smoke

Show marker help:

    pytest --markers

Using the working Python installation:

    C:\Python313\python.exe -m pytest -v

Install a package with working Python:

    C:\Python313\python.exe -m pip install PACKAGE

Playwright version:

    C:\Python313\python.exe -m playwright --version

Install Chromium:

    C:\Python313\python.exe -m playwright install chromium

Verify import:

    C:\Python313\python.exe -c "import playwright; print('Playwright is working')"


============================================================
46. FINAL MENTAL MODEL
============================================================

Think of Pytest as the TEST MANAGER.

    Pytest
       |
       +-- Finds tests
       |       -> Collection
       |
       +-- Prepares resources
       |       -> Fixtures
       |
       +-- Runs tests
       |       -> Execution
       |
       +-- Handles categories
       |       -> Markers
       |
       +-- Repeats test data
       |       -> Parametrize
       |
       +-- Controls lifecycle
       |       -> Hooks
       |
       +-- Produces results
       |       -> Reporting
       |
       +-- Adds external capabilities
               -> Plugins


Think of Playwright as the BROWSER AUTOMATION TOOL.

    Playwright
       |
       +-- Browser
       |
       +-- Page
       |
       +-- Locator
       |
       +-- Click
       +-- Fill
       +-- Press
       +-- Navigate
       |
       v
    Website


Think of Page Object Model as the ORGANIZATION LAYER.

    Test
      |
      v
    Page Object
      |
      v
    Playwright
      |
      v
    Browser
      |
      v
    Website


============================================================
END OF README
============================================================

Current main goal:
Build a complete Pytest + Playwright automation project while understanding
what every component does instead of simply copying code.

The most important principle learned:
UNDERSTAND THE TEST FRAMEWORK FIRST, THEN BUILD THE AUTOMATION.

