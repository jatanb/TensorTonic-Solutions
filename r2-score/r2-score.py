import numpy as np

def r2_score(y_true: list, y_pred: list) -> float:
    if y_true==y_pred:
        return 1.0
    y_true=np.asarray(y_true,dtype=float)
    y_pred=np.asarray(y_pred,dtype=float)

    num=np.sum((np.subtract(y_true,y_pred))**2)
    deno=np.sum((np.subtract(y_true,np.mean(y_true)))**2)

    return 1-(num/deno) if deno!=0 else 0.0