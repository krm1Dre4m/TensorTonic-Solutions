import numpy as np

def exp_power_backward(x: float, exponent: float, upstream_gradient: float) -> tuple:
    x = np.float64(x)

    return (
        np.float64(np.exp(x)),
        np.float64(upstream_gradient * np.exp(x)),
        np.float64(np.pow(x, exponent)),
        np.float64(0 if exponent == 0 else upstream_gradient * exponent * np.pow(x, exponent - 1))
    )