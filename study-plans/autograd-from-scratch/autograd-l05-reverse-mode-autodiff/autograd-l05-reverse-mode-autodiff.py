
import numpy as np

def forward(op, inputs):
    if op == "add":
        return inputs[0] + inputs[1]

    if op == "mul":
        return inputs[0] * inputs[1]

    if op == "tanh":
        return np.tanh(inputs[0])

def backward(op, inputs, upstream):
    if op == "add":
        return [upstream, upstream]

    if op == "mul":
        return [
            upstream * inputs[1],
            upstream * inputs[0]
        ]

    if op == "tanh":
        return [
            upstream * (1 - np.tanh(inputs[0]) ** 2)
        ]

def reverse_mode_autodiff(leaves: list, operations: list, output_id: str) -> tuple:

    values = {
        leaf["id"]: np.float64(leaf["value"])
        for leaf in leaves
    }

    graph = {
        node["id"]: node
        for node in operations
    }

    visited = set()
    ordered = []

    # Topological sort
    def dfs(node):
        if node in visited:
            return

        visited.add(node)

        if node in graph:
            for parent in graph[node]["parents"]:
                dfs(parent)

        ordered.append(node)

    dfs(output_id)

    # Forward pass
    for node in ordered:
        if node in graph:
            op = graph[node]["op"]
            parents = graph[node]["parents"]
            inputs = [values[p] for p in parents]

            values[node] = forward(op, inputs)

    # Initialize gradients
    gradients = {
        node: np.float64(0)
        for node in ordered
    }

    gradients[output_id] = np.float64(1)

    # Backward pass
    for node in reversed(ordered):
        if node in graph:
            op = graph[node]["op"]
            parents = graph[node]["parents"]
            inputs = [values[p] for p in parents]

            parent_grads = backward(
                op, inputs, gradients[node]
            )

            for parent, grad in zip(parents, parent_grads):
                gradients[parent] += grad

    return (
        np.float64(values[output_id]),
        {
            leaf["id"]: np.float64(gradients[leaf["id"]])
            for leaf in leaves
            if leaf["id"] in visited
        }
    )
