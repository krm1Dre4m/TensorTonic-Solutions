import numpy as np

def matrix_trace(A: list) -> float:
    r = len(A)
    c = len(A[0])
    sum = 0.0
    for i in range (r):
        for j in range (c):
            if i == j:
                sum += float(A[i][j])
    return sum
    pass