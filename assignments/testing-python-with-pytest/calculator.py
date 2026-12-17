def add(first: float, second: float) -> float:
    return first + second


def divide(dividend: float, divisor: float) -> float:
    if divisor == 0:
        raise ValueError("Cannot divide by zero.")
    return dividend / divisor
