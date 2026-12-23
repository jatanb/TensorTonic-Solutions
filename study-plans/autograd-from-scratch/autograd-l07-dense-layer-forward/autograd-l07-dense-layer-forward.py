import torch

def dense_layer_forward(inputs: torch.Tensor, weight_matrix: torch.Tensor, biases: torch.Tensor, nonlinear: bool) -> torch.Tensor:

    ans=weight_matrix@inputs+biases

    return torch.tanh(ans) if nonlinear else ans
        
