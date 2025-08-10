import pytest

@pytest.mark.important
def test_greater():
    num = 100
    # This test will intentionally fail since 100 is not greater than 100
    assert num > 100

@pytest.mark.important
def test_greater_equal():
    num = 100
    # This test will pass because 100 is equal to 100
    assert num >= 100

@pytest.mark.others
def test_less():
    num = 100
    # This test will pass because 100 is less than 200
    assert num < 200

	
# pytest -m <markername> -v