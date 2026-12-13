def partial_derivation(a: float, b: float, c: float):
    return a * b + c

def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    d_a = partial_derivation(a + h, b, c)
    d_b = partial_derivation(a, b + h, c)
    d_c = partial_derivation(a, b, c + h)
    d_norm = partial_derivation(a, b, c)

    return [d_norm, (d_a - d_norm) / h, (d_b - d_norm) / h, (d_c - d_norm) / h]
    pass
