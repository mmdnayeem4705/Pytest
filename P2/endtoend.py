from main import add 

def run():
    a,b = 10, 5
    print(a, "+", b, "=", add(a,b))

def test_all():
    test_endtoend()  
    assert add(10, 5) == 15
    assert add(-3, -7) == -10
    assert add(-3, 7) == 4
    assert add(3, -7) == -4  

def test_endtoend(capsys):
    run()
    out = capsys.readouterr().out
    assert out == "10 + 5 = 15\n"
      