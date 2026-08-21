╔══════════════════════════════════════════════════════════════════════╗
║          🐍 PYTEST + PLAYWRIGHT COMPLETE LEARNING README            ║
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

Example:

    def add(a, b):
        return a + b

Run the test:

    pytest
    

══════════════════════════════════════════════════════════════════════
                     BASIC PYTEST COMMANDS
══════════════════════════════════════════════════════════════════════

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


══════════════════════════════════════════════════════════════════════
                     TEST DISCOVERY
══════════════════════════════════════════════════════════════════════

Pytest automatically discovers test files.

Common test file names:

    test_*.py


Common test function names:

    def test_login():
        pass

    def test_search():
        pass

    def test_user_added():
        pass


══════════════════════════════════════════════════════════════════════
                     FIXTURE SETUP + TEARDOWN
══════════════════════════════════════════════════════════════════════

Fixtures can perform setup before a test and cleanup after a test.

Everything BEFORE yield:

    🔵 SETUP


The value after yield:

    🟢 DATA GIVEN TO TEST


Everything AFTER yield:

    🔴 TEARDOWN / CLEANUP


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

Meaning:

    4 tests were found.

    2 tests were selected.

    2 tests were not selected.

Example:

    pytest -m smoke
    
══════════════════════════════════════════════════════════════════════
               MOST IMPORTANT CONCEPTS TO REMEMBER
══════════════════════════════════════════════════════════════════════
       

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
