import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    EPS = 1e-7
    v = np.asarray(v, dtype = float)
    norm = np.sum(v ** 2, axis = -1, keepdims = True) ** 0.5
    return  v / (norm + EPS)