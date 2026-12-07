import numpy as np

def swish(x: list) -> np.ndarray:
    x=np.asarray(x,dtype=float)

    sigma=1/(1+np.exp(-x))

    return x*sigma