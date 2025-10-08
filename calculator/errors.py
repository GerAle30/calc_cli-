# error.py for the calculator error report

class CalcError(Exception):
    """Base class for calculator errors."""
    pass


class InvalidOperandError(CalcError):
    """Raised when an operand is not a valid number."""
    pass


class DivisionByZeroError(CalcError):
    """Raised on division by zero."""
    pass
