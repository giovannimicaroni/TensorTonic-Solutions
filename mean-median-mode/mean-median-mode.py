from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    results = {}
    n = len(x)
    sorted_x = sorted(x)
    
    if n % 2 == 1:
        median = sorted_x[(n-1)//2]
    else:
        median = (sorted_x[(n-1)//2] + sorted_x[(n-1)//2 + 1])/2

    sum = 0
    occurences = {}
    for value in x:
        sum += value
        if value not in occurences.keys():
            occurences[value] = 1
        else:
            occurences[value] += 1

    mean = sum / n
    mode = max(sorted(occurences), key=occurences.get)
    results["mean"] = mean
    results["median"] = median
    results["mode"] = mode
    
    return results