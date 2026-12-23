import pytest

from calc import add, sub, mul, div, mod, calculate


def test_add():
    assert add(25, 30) == 55


def test_subtract():
    assert sub(30, 12) == 18


def test_multiply():
    assert mul(5, 4) == 20


def test_divide():
    assert div(20, 5) == 4


def test_modulo():
    assert mod(10, 3) == 1


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        div(10, 0)


def test_invalid_operation():
    with pytest.raises(ValueError):
        calculate("9", 10, 5)