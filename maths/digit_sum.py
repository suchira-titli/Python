"""
Sum of digits of a number.

This module provides a function to calculate the sum of digits
of a given non-negative integer.

Example:
>>> sum_of_digits(123)
6
"""


def sum_of_digits(number: int) -> int:
    """
    Calculate the sum of digits of a non-negative integer.

    :param number: non-negative integer
    :return: sum of digits
    """
    if number < 0:
        raise ValueError("Number must be non-negative")

    total = 0
    while number > 0:
        total += number % 10
        number //= 10

    return total
