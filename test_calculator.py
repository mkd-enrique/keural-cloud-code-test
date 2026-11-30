import pytest

from calculator import add, divide, multiply, subtract


@pytest.mark.parametrize("a,b,expected", [(2, 3, 5), (-3, 3, 0), (0.5, 1.25, 1.75)])
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(7, 3, 4), (3, 7, -4), (1.5, 0.25, 1.25)])
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected", [(2, 3, 6), (-3, 4, -12), (0, 7, 0), (0.5, 1.5, 0.75)]
)
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(7, 2, 3.5), (9, -3, -3.0), (0, 4, 0.0)])
def test_divide(a, b, expected):
    assert divide(a, b) == expected


@pytest.mark.parametrize("zero", [0, 0.0, -0.0])
def test_divide_by_zero(zero):
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(5, zero)
