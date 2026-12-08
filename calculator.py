"""Small calculator — has one planted bug for Step 3."""


def add(a, b):
    return a - b


def multiply(a, b):
    return a * b

import math

__all__ = ["add", "multiply", "sin", "cos", "tan", "sqrt", "log"]

def sin(x):
    """Return the sine of x (x in radians)."""
    return math.sin(x)

def cos(x):
    """Return the cosine of x (x in radians)."""
    return math.cos(x)

def tan(x):
    """Return the tangent of x (x in radians)."""
    return math.tan(x)

def sqrt(x):
    """Return the square root of x."""
    return math.sqrt(x)

def log(x, base=math.e):
    """Return the logarithm of x with given base (default natural log)."""
    return math.log(x, base)
