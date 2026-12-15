def local_vjp(operation: str, inputs: list, output: float, upstream_gradient: float) -> list:
    if operation == "add":
        return [upstream_gradient, upstream_gradient]
    if operation == "mul":
        return [upstream_gradient * inputs[1], upstream_gradient * inputs[0]]
    if operation == "tanh":
        return [upstream_gradient * (1 - output ** 2)]
    pass
