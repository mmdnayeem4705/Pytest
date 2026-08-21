import pytest

@pytest.mark.groupone
def test_one():
    assert 1 + 1 == 2
    print("Test one passed!")

@pytest.mark.grouptwo
def test_two():
    assert 1 + 8 == 9
    print("Test two passed!")    

@pytest.mark.groupone
def test_three():
    assert 5 + 8 == 13
    print("Test three passed!")    

@pytest.mark.grouptwo
def test_four():
    assert 2 + 10 == 12
    print("Test four passed!")    