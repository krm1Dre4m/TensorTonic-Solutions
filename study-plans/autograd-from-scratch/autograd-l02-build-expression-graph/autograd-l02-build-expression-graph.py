def build_expression_graph(leaves: list, operations: list) -> tuple:
    nodes = {}
    for leaf in leaves:
        nodes[leaf["id"]] = {
            "id": leaf["id"],
            "data": leaf["data"],
            "grad": 0.0,
            "op": '',
            "parents": []
        }
        last_id = "only"
        
    for op in operations:
        last_id = op["id"]
        data = (
            nodes[op["left"]]["data"] + nodes[op["right"]]["data"] 
            if op["op"] == '+' 
            else nodes[op["left"]]["data"] * nodes[op["right"]]["data"]
        )
        node_id = op["id"]
        nodes[node_id] = {
            "id": node_id,
            "data": data,
            "grad": 0.0,
            "op": op["op"],
            "parents": [op["left"], op["right"]]
        }
    return list(nodes.values()), last_id
