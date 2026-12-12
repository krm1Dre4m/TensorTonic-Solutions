import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    v = np.asarray(v, dtype = float)
    return np.sum(v**2, axis = -1) ** 0.5
    pass