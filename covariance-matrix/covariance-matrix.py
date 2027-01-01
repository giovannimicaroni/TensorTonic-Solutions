import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    X_array = np.array(X)
    X_array = X_array - X_array.mean(axis=0)

    return (X_array.T @ X_array) / (len(X) - 1)
    