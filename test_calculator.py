from calculator import add,subtract,multiply,divide,circle_area,power

def test_add(): #arrange is 2,3 being input, act and assert are being combined into one line on the function
    assert add(2,3) == 5

def test_subtract():
    assert subtract(7,3) == 4 #7-3

def test_multiply():
    assert multiply(2,3) == 6 #2*3

def test_divide():
    assert divide(15,3) == 5 #15/3


def test_circle_area():
    assert circle_area(-4) == "Error"

def test_circle_area():
    assert circle_area(2) == 12.56 #2^2 * 3.14

def test_power():
    assert power(2,3) == 8 #2**3 is 8
