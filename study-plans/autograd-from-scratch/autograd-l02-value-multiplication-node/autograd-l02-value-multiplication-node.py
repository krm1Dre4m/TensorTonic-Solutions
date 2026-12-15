def value_multiplication_node(left: dict, right: dict, output_id: str) -> dict:
    
    output = {
        "id": output_id, 
        "data": left["data"] * right["data"], 
        "grad": 0.0, 
        "op": '*',
        "parents": [left, right] 
    }
    
    return output
