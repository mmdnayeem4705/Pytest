import pytest
import sys
from users import users


def test_user_added(user_data):
    username, password = user_data

    assert username in users
    assert users[username] == password


def test_password_added(user_data):
    username, password = user_data

    assert users[username] == password


@pytest.mark.parametrize(
    "username, password",
    [("nayeem", "pass123"), ("bob", "secure456")]
)
def test_multiple_users_added(username, password):
    from users import add_user, remove_user
    print(f"Testing with username: {username}, password: {password}")

    remove_user(username)  # Ensure user is removed before test
    add_user(username, password)

    assert username in users
    assert users[username] == password

    remove_user(username)  # Clean up after test

@pytest.mark.skip(reason="This test is currently skipped.")
def test_functionality():
    assert 3 + 6 == 9    

@pytest.mark.skipif(sys.platform == "win32", reason="This test is skipped on Windows.")
def test_only_on_non_windows():
    assert sys.platform != "win32"

@pytest.mark.xfail(reason="This test is expected to fail.")
def test_expected_failure():
    assert 1 + 1 == 3    


