import torch

def tanh_forward_backward(x: torch.Tensor, upstream_gradient: torch.Tensor) -> tuple:
    x = torch.as_tensor(x)
    y = torch.tanh(x)
    return y, upstream_gradient * (1 - torch.square(y))
