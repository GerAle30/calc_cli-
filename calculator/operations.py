# operations.py

from .errors import DivisionByZeroError, InvalidOperandError

def _to_number(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        raise InvalidOperandError(f"Invalid operand: {x!r}")


def add(a, b):
    return _to_number(a) + _to_number(b)


def sub(a, b):
    return _to_number(a) - _to_number(b)


def mul(a, b):
    return _to_number(a) * _to_number(b)


def div(a, b):
    b = _to_number(b)
    if b == 0:
        raise DivisionByZeroError("Cannot divide by zero")
    return _to_number(a) / b
