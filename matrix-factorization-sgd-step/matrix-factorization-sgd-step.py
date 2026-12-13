import numpy as np

def matrix_factorization_sgd_step(U: list, V: list, r: float, lr: float, reg: float) -> list:
    U, V = np.asarray(U), np.asarray(V)
    e = r - U.T @ V
    U_new = U + lr * (e * V - reg * U)
    V_new = V + lr * (e * U - reg * V)
    return U_new, V_new
    pass