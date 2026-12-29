import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    n = len(x)
    if n != len(y):
        return None
    result = 0.
    for i in range(n):
        result += x[i] * y[i]
    return result