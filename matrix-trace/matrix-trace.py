import numpy as np

def matrix_trace(A: list) -> float:
    total = 0.0
    for i in range(min(len(A), len(A[0]))):
        total += float(A[i][i])
    return total