# tests/test_cal.py
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from calculator.operations import add, sub, mul, div
from calculator.errors import InvalidOperandError, DivisionByZeroError

def test_add_basic():
    assert add(2, 3) == 5
    assert add("2", "3") == 5

def test_sub_basic():
    assert sub(5, 2) == 3
    assert sub("5", "2") == 3

def test_mul_basic():
    assert mul(4, 2.5) == 10

def test_div_basic():
    assert div(10, 4) == 2.5

def test_div_by_zero():
    with pytest.raises(DivisionByZeroError):
        div(1, 0)

@pytest.mark.parametrize("a,b", [("x", 1), (None, 2), ("1.2.3", "4")])
def test_invalid_operands(a, b):
    with pytest.raises(InvalidOperandError):
        add(a, b)
