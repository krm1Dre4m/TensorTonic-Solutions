import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    X = np.asarray(X)
    x_max, x_min = np.max(X, axis = axis, keepdims = True), np.min(X, axis = axis, keepdims = True)

    return (X - x_min) / (x_max - x_min + eps)
        
    pass