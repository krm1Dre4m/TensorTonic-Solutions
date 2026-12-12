import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    x, y = np.asarray(x), np.asarray(y)
    return np.sqrt(np.sum((x - y) ** 2))
    pass