import numpy as np

def softmax(x: list) -> np.ndarray:
    x = np.asarray(x)

    m = np.max(x, axis=-1, keepdims=True)
    e = np.exp(x - m)

    return e / np.sum(e, axis=-1, keepdims=True)