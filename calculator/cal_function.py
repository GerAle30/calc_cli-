#!/usr/bin/env python3
# calculator.py
import argparse
from .operations import add, sub, mul, div
from .errors import CalcError

OPS = { 
    "add": add,
    "sub": sub,
    "mul": mul,
    "div": div,
    "+": add,
    "-": sub,
    "*": mul,
    "/": div,
}


def parse_args():
    parser = argparse.ArgumentParser(
        prog="calc",
        description="Simple CLI calculator"
    )
    parser.add_argument("op", help="Operation (add, sub, mul, div or + - * /)")
    parser.add_argument("a", help="First operand (number)")
    parser.add_argument("b", help="Second operand (number)")
    return parser.parse_args()


def main():
    args = parse_args()
    op = OPS.get(args.op)
    if op is None:
        print("Error: Unknown operation. Use add|sub|mul|div or + - * /")
        return 2
    try:
        result = op(args.a, args.b)
        
        if result.is_integer():
            print(int(result))
        else:
            print(result)
        return 0
    except CalcError as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
