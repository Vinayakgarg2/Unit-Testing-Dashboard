# ====== ACTUAL CODE ======
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def is_even(num):
    return num % 2 == 0


# ====== TEST CASES ======

def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    assert add(-2, -3) == -5

def test_subtract():
    assert subtract(10, 5) == 5

def test_divide_normal():
    assert divide(10, 2) == 5

def test_divide_zero():
    assert divide(10, 0) == "Cannot divide by zero"

def test_even_true():
    assert is_even(4) == True

def test_even_false():
    assert is_even(5) == False