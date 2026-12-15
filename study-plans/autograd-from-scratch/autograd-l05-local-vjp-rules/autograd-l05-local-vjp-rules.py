def local_vjp(operation: str, inputs: list, output: float, upstream_gradient: float) -> list:
    if operation == "add":
        return [float(upstream_gradient), float(upstream_gradient)]
    if operation == "mul":
        return [float(upstream_gradient * inputs[1]), float(upstream_gradient * inputs[0])]
    if operation == "tanh":
        return [float(upstream_gradient * (1 - output ** 2))]
    return []
