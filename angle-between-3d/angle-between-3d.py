import numpy as np

def angle_between_3d(v: list, w: list) -> float:
    EPS = 1e-7
    v, w = np.asarray(v), np.asarray(w)
    norm_v, norm_w = np.sqrt(np.sum(v ** 2)), np.sqrt(np.sum(w ** 2))
    return np.arccos(np.sum(v * w) / (norm_v * norm_w))
    pass