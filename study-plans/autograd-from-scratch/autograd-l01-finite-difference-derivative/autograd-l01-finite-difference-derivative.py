import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    size = len(coefficients)
    f_x = sum(coefficients[k] * (x ** k) for k in range(size))
    f_x_h = sum(coefficients[k] * ((x + h) ** k) for k in range(size))
    return [f_x, f_x_h, (f_x_h - f_x) / h]
    pass
