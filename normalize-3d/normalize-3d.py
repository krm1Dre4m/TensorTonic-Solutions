import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    v = np.asarray(v, dtype = float)
    norm = np.sum(v ** 2, axis = -1, keepdims = True) ** 0.5

    return  np.where(norm == 0, 0.0, v / norm)