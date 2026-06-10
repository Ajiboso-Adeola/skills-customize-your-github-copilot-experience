"""
Calculator module for testing and debugging practice
Students will write tests for these functions
"""


def add(a, b):
    """Add two numbers"""
    return a + b


def subtract(a, b):
    """Subtract b from a"""
    return a - b


def multiply(a, b):
    """Multiply two numbers"""
    return a * b


def divide(a, b):
    """Divide a by b. Raises ValueError if b is 0."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a, b):
    """Raise a to the power of b"""
    return a ** b


def square_root(a):
    """Calculate the square root of a number"""
    if a < 0:
        raise ValueError("Cannot calculate square root of negative number")
    return a ** 0.5
