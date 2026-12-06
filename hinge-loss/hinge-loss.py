import numpy as np

def hinge_loss(y_true: list, y_score: list, margin: float = 1.0, reduction: str = "mean") -> float:

    y_true=np.asarray(y_true,dtype=float)
    y_score=np.asarray(y_score,dtype=float)

    ans=np.maximum(0.0,margin-y_true*y_score)
    if reduction=="mean":
        return np.mean(ans)
    return np.sum(ans)