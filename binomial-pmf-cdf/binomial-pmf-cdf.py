import math

def arrange(n, k):
    return math.factorial(n)/(math.factorial(k) * math.factorial(n - k))

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    pmf = arrange(n, k) * math.pow(p, k) * math.pow(1 - p, n - k)
    cdf = sum([arrange(n, i) * math.pow(p, i) * math.pow(1 - p, n - i) for i in range(k+1)])

    return {"pmf": pmf, "cdf": cdf}
    
    