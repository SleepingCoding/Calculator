
import pytest

from calculator_functions import add, subtract, multiply, divide


def test_addition():
    assert add(5, 3) == 8


def test_subtraction():
    assert subtract(10, 4) == 6


def test_multiplication():
    assert multiply(6, 3) == 18


def test_division():
    assert divide(20, 4) == 5


def test_division_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
