def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def mod(a, b):
    """Mathematical modulo: always non-negative remainder."""
    if b == 0:
        raise ZeroDivisionError("modulo by zero")
    r = a % b
    # Python's % already matches mathematical modulo when b > 0,
    # but when b < 0 we need to ensure non-negative result.
    if r < 0:
        r += abs(b)
    return r
