import numpy as np

def angle_between_3d(v: list, w: list) -> float:
    v, w = np.asarray(v), np.asarray(w)
    norm_v, norm_w = np.sqrt(np.sum(v ** 2)), np.sqrt(np.sum(w ** 2))
    if norm_v == 0 or norm_w == 0:
        return np.nan
    return np.arccos(np.sum(v * w) / (norm_v * norm_w))
    pass