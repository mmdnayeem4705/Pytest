from main import add 
from main import subtract
from main import divide
from main import multiply
    
def test_add():
    res = add(3, 7)
    assert res == 10

def test_subtract():
    res = subtract(1, 3)
    assert res == -2

def test_multiply():
    res = multiply(3, 7)
    assert res == 21

def test_divide():
    res = divide(10, 2)
    assert res == 5

def test_add_and_subtract():
    res = add(3, 7)
    assert res == 10
    res = subtract(1, 3)
    assert res == -2

def test_multiply_and_divide():
    res = multiply(3, 7)
    assert res == 21
    res = divide(10, 2)
    assert res == 5

def test_divide_by_zero():
    try:
        divide(10, 0)
    except ValueError as e:
        assert str(e) == "Cannot divide by zero"
    else:
        assert False, "Expected ValueError for division by zero"        

def test_add_with_negative_numbers():
    res = add(-3, -7)
    assert res == -10
    res = add(-3, 7)
    assert res == 4
    res = add(3, -7)
    assert res == -4            

def test_all_functions():
    test_add()
    test_subtract()
    test_multiply()
    test_divide()
    test_divide_by_zero()
    test_add_with_negative_numbers()

    assert add(3, 7) == 10
    assert subtract(1, 3) == -2     
    assert divide
    assert multiply(3, 7) == 21

