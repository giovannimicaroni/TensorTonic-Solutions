import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    bernoulli = {}
    pmf = []
    
    for value in x:
        if value:
            pmf.append(p)
        else:
            pmf.append(1-p)

    bernoulli["pmf"] = pmf
    bernoulli["mean"] = p
    bernoulli["variance"] = p*(1-p)
    
    return bernoulli