import pytest

def pytest_sessionstart(session):
    print("\nStarting test session...")
    pass


def pytest_collection_modifyitems(session, config, items):
    total_testcases = len(items)
    print(f"\nTotal test cases collected: {total_testcases}")
    print("\nCollected test items:")
    for item in items:
        print(f"- {item.name}")
    pass

def pytest_runtest_setup(item):
    print(f"\nSetting up test:[call] {item.name}")
    pass

def pytest_runtest_teardown(item, nextitem):
    print(f"\nTearing down test:[call] {item.name}")
    pass

def pytest_sessionfinish(session, exitstatus):
    print("\nTest session finished.")
    pass

