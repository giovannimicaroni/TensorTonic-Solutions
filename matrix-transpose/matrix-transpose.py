import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    a1 = np.array(A)
    i, j = a1.shape
    At = np.zeros((j, i))
    for row in range(i):
        for column in range(j):
            At[column, row] = a1[row, column]

    return At
    
    
