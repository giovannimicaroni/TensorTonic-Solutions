import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    a1 = np.array(a)
    b1 = np.array(b)
    norm_a = np.sqrt(np.sum(a1*a1))
    norm_b = np.sqrt(np.sum(b1*b1))
    dot = np.dot(a1, b1)
    if int(norm_a) == 0 or int(norm_b) == 0:
        return 0.0
    else:
        return dot/(norm_a*norm_b)