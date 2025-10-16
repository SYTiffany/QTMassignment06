from __future__ import annotations

from typing import Union


def factorial(n: int) -> int:
    """Return n! for integer n >= 0.

    Args:
        n: non-negative integer

    Returns:
        n! as an integer

    Raises:
        TypeError: if n is not an int
        ValueError: if n is negative
    """
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be >= 0")
    if n == 0:
        return 1

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
