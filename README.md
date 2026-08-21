╔══════════════════════════════════════════════════════════════════════╗
║          🐍 PYTEST + PLAYWRIGHT COMPLETE LEARNING README             ║
╚══════════════════════════════════════════════════════════════════════╝


📌 PROJECT INFORMATION
══════════════════════════════════════════════════════════════════════

Project Name : Python_pp
Main Topics  : Pytest + Playwright + Selenium
OS           : Windows
Python       : 3.13.5
Pytest       : Pytest
Playwright   : 1.61.0
Browser      : Chromium


══════════════════════════════════════════════════════════════════════
                     WHAT IS PYTEST?
══════════════════════════════════════════════════════════════════════

Pytest is a Python testing framework used to write and execute
automated tests.

Instead of manually running a program and checking the result,
we write test functions containing assertions.

Example:

    def add(a, b):
        return a + b


    def test_add():
        assert add(2, 3) == 5


Run the test:

    pytest


Pytest finds the test automatically and executes it.


══════════════════════════════════════════════════════════════════════
                     BASIC PYTEST COMMANDS
══════════════════════════════════════════════════════════════════════

Run all tests:

    pytest


Verbose mode:

    pytest -v

    -v = verbose


Quiet mode:

    pytest -q

    -q = quiet


Show print() output:

    pytest -s

    -s = show output


Combine:

    pytest -s -q


Run a particular file:

    pytest test_users.py


Run a particular directory:

    pytest tests/


Run one particular test:

    pytest test_users.py::test_user_added


Run tests containing a keyword:

    pytest -k user


Run tests using a marker:

    pytest -m smoke


Show registered markers:

    pytest --markers


⚠️ IMPORTANT:

Use lowercase:

    pytest -s -q

NOT:

    pytest -S -Q


══════════════════════════════════════════════════════════════════════
                     ASSERTIONS
══════════════════════════════════════════════════════════════════════

Assertions verify whether the actual result is what we expected.

Examples:

    assert 2 + 3 == 5

    assert username in users

    assert users[username] == password

    assert response.status_code == 200

    assert value != expected


If the assertion is TRUE:

    ✅ PASSED


If the assertion is FALSE:

    ❌ FAILED


Simple meaning:

    assert = "Check whether this is true."


══════════════════════════════════════════════════════════════════════
                     TEST DISCOVERY
══════════════════════════════════════════════════════════════════════

Pytest automatically discovers test files.

Common test file names:

    test_*.py

or:

    *_test.py


Common test function names:

    def test_login():
        pass

    def test_search():
        pass

    def test_user_added():
        pass


Example:

    project/
    │
    ├── test_login.py
    ├── test_search.py
    └── test_users.py


══════════════════════════════════════════════════════════════════════
                     PYTEST FIXTURES
══════════════════════════════════════════════════════════════════════

A fixture prepares data or resources required by a test.

Example:

    import pytest


    @pytest.fixture
    def user_data():
        return "nayeem", "testpass"


Test:

    def test_user(user_data):

        username, password = user_data

        assert username == "nayeem"
        assert password == "testpass"

══════════════════════════════════════════════════════════════════════
                     FIXTURE SETUP + TEARDOWN
══════════════════════════════════════════════════════════════════════

Fixtures can perform setup before a test and cleanup after a test.

Example:

    @pytest.fixture
    def user_data():

        username = "nayeem"
        password = "testpass"

        add_user(username, password)

        yield username, password

        remove_user(username)


Everything BEFORE yield:

    🔵 SETUP


The value after yield:

    🟢 DATA GIVEN TO TEST


Everything AFTER yield:

    🔴 TEARDOWN / CLEANUP

══════════════════════════════════════════════════════════════════════
                     FIXTURE SCOPES
══════════════════════════════════════════════════════════════════════

Fixtures have scopes that control how often they are created.

Common scopes:

    function
    class
    module
    session

Example:

    @pytest.fixture
    def data():
        pass
══════════════════════════════════════════════════════════════════════
              FIXTURE vs PARAMETRIZE vs MARKER
══════════════════════════════════════════════════════════════════════

These are very important concepts.

FIXTURE:

    Prepares data/resources.

    Fixture = PREPARE


PARAMETRIZE:

    Runs the same test with different data.

    Parametrize = REPEAT WITH DIFFERENT DATA


MARKER:

    Categorizes the test.

    Marker = LABEL


Easy memory:

    🔧 Fixture      → Prepare

    🔁 Parametrize  → Different data

    🏷️ Marker       → Category

══════════════════════════════════════════════════════════════════════
                     PYTEST LIFECYCLE
══════════════════════════════════════════════════════════════════════

The complete concept:

              🟢 SESSION START
                     ↓
              📦 COLLECTION
                     ↓
              🔧 FIXTURE SETUP
                     ↓
              ▶️ TEST EXECUTION
                     ↓
              📊 REPORTING
                     ↓
              🧹 FIXTURE TEARDOWN
                     ↓
              🔴 SESSION FINISH

══════════════════════════════════════════════════════════════════════
                     DESELECTED TESTS
══════════════════════════════════════════════════════════════════════

Example:

    collected 4 items / 2 deselected / 2 selected


Meaning:

    4 tests were found.

    2 tests were selected.

    2 tests were not selected.

The unselected tests are called:

    DESELECTED

Example:

    pytest -m smoke
    
══════════════════════════════════════════════════════════════════════
               MOST IMPORTANT CONCEPTS TO REMEMBER
══════════════════════════════════════════════════════════════════════
Think of PLAYWRIGHT as the BROWSER AUTOMATION TOOL:

    🎭 PLAYWRIGHT
       │
       ├── 🌐 Browser
       │
       ├── 📄 Page
       │
       ├── 🔎 Locator
       │
       ├── 🖱️ Click
       │
       ├── ⌨️ Fill
       │
       ├── ↵ Press
       │
       └── 🔗 Navigate
       

⭐ MOST IMPORTANT MEMORY TRICK ⭐

    🔧 Fixture      = PREPARE

    🔁 Parametrize  = REPEAT

    🏷️ Marker       = LABEL

    🪝 Hook         = LIFECYCLE ACTION

    🔌 Plugin       = EXTENSION

    📦 Collection   = FIND TESTS

    ▶️ Execution    = RUN TESTS

    📊 Reporting    = SHOW RESULTS

    🏗️ POM          = ORGANIZE AUTOMATION

    🎭 Playwright   = AUTOMATE BROWSER
