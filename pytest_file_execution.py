def test_greater():
    num = 100
    assert num > 50  # Checks that 100 is greater than 50

def test_greater_equal():
    num = 100
    assert num >= 100  # Checks that 100 is greater than or equal to 100

def test_less():
    num = 100
    assert num < 200  # Checks that 100 is less than 200

def test_less_equal():
    num = 100
    assert num <= 100  # Checks that 100 is less than or equal to 100

def test_not_equal():
    num1 = 100
    num2 = 200
    assert num1 != num2  # Checks that 100 is not equal to 200

def test_in_range():
    num = 75
    assert 50 <= num <= 100  # Checks if 75 is within the range 50 to 100

def test_string_contains():
    greeting = "Hello, World!"
    assert "World" in greeting  # Checks if "World" is in the greeting string


# pytest -v
# pytest -k great -v