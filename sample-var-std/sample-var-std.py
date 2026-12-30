import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x_array = np.array(x)
    sample_mean = x_array.mean()
    
    deviations = np.zeros(x_array.shape)
    deviations = np.square(x_array - sample_mean)
    
    variance = np.sum(deviations)/(len(x)-1)
    std = np.sqrt(variance)
    
    return {"variance": variance, "standard_deviation": std}