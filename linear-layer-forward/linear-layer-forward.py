import numpy as np
def linear_layer_forward(X: list, W: list, b: list) -> list:
    x=np.asarray(X,dtype=float)
    w=np.asarray(W,dtype=float)
    b=np.asarray(b,dtype=float)


    return x@w+b
            