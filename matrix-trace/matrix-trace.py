import numpy as np

def matrix_trace(A: list) -> float:
    A = np.asarray(A)
    return np.sum(np.diag(A))
    pass