import numpy as np

def geometric_pmf_mean(k: list, p: float) -> dict:
    return {
        "pmf": [(1 - p) ** (i - 1) * p for i in k],
        "mean": 1 / p
    }
    pass