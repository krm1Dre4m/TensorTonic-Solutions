import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    X, y = np.asarray(X), np.asarray(y)

    return np.linalg.inv(X.T @ X + lam * np.identity(X.shape[1])) @ X.T @ y