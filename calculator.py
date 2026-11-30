"""
Scientific calculator with basic operations.
"""

import math

def add(a, b):
    """Return sum of a and b."""
    return a + b

def subtract(a, b):
    """Return a - b."""
    return a - b

def multiply(a, b):
    """Return product of a and b."""
    return a * b

def divide(a, b):
    """Return a / b. Raises ZeroDivisionError if b is zero."""
    return a / b

def power(a, b):
    """Return a raised to the power of b."""
    return a ** b

def sqrt(x):
    """Return square root of x. Raises ValueError for negative."""
    return math.sqrt(x)

def sin(x):
    """Return sine of x (radians)."""
    return math.sin(x)

def cos(x):
    """Return cosine of x (radians)."""
    return math.cos(x)

def tan(x):
    """Return tangent of x (radians)."""
    return math.tan(x)

def log(x, base=math.e):
    """Return logarithm of x with given base."""
    return math.log(x, base)
