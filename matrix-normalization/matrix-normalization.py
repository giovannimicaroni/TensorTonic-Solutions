import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    matrix_np = np.array(matrix)
    
    if norm_type == "max":
        if axis is not None:
            axis_max = np.max(np.abs(matrix_np), axis=axis, keepdims=True)
            axis_max[axis_max == 0] = 1
            normalized_matrix = matrix_np / axis_max
        else:
            dividing = np.max(np.abs(matrix_np))
            if not dividing:
                dividing = 1
            normalized_matrix = matrix_np / dividing
            
    elif norm_type == "l1":
        if axis is not None:
            axis_sums = np.abs(matrix_np).sum(axis=axis, keepdims=True)
            axis_sums[axis_sums == 0] = 1
            normalized_matrix = matrix_np / axis_sums
        else:
            dividing = np.abs(matrix_np).sum()
            if not dividing:
                dividing = 1
            normalized_matrix = matrix_np / dividing
        
    elif norm_type == "l2":
        if axis is not None:
            axis_sums = np.sqrt((matrix_np ** 2).sum(axis=axis, keepdims=True))
            axis_sums[axis_sums == 0] = 1
            normalized_matrix = matrix_np / axis_sums
        else:
            dividing = np.sqrt((matrix_np ** 2).sum())
            if not dividing:
                dividing = 1
            normalized_matrix = matrix_np / dividing

    return normalized_matrix
    