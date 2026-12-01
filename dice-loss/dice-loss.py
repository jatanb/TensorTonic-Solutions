import numpy as np

def dice_loss(p: list, y: list, eps: float = 1e-8) -> float:

    num=0
    p=np.asarray(p,dtype=float)
    y=np.asarray(y,dtype=float)

    ans=float(2*np.sum(p*y)+eps)/(np.sum(p)+np.sum(y)+eps)

    return 1-ans