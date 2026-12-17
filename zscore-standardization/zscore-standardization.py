import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    X = np.asarray(X)

    mean = np.mean(X, axis = axis, keepdims = True)
    std_dev = ((np.sum((X - mean) ** 2, axis = axis, keepdims = True)) / X.shape[axis]) ** 0.5

    return (X - mean) / np.where(std_dev > eps, std_dev, eps)
    pass