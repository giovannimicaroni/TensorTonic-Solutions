import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """

    x_array = np.array(x)
    p_array = np.array(p)

    return np.array(x_array * p_array).sum()