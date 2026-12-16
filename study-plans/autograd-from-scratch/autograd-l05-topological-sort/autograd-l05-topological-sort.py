def topological_sort(nodes: list, output_id: str) -> list:
    graph = {node["id"]: node["parents"] for node in nodes}
    reachable = set()
    ordered = []
    processed = set()

    def dfs(node):
        if node in reachable:
            return

        reachable.add(node)

        for parent in graph[node]:
            dfs(parent)

    dfs(output_id)

    while len(ordered) < len(reachable):
        for node in graph:
            if node not in reachable or node in processed:
                continue

            if all(p in processed for p in graph[node]):
                ordered.append(node)
                processed.add(node)
                break

    return ordered