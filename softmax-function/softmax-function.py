import numpy as np

def softmax(x: list) -> np.ndarray:
    x = np.asarray(x)
    if np.ndim(x) == 1:
        m = max(x)
        sum = np.sum(np.exp(x - m))
    else:
        m = np.max(x, axis = 1, keepdims = True)
        sum = np.sum(np.exp(x - m), axis = 1, keepdims = True)

    return np.exp(x - m) / sum
    pass