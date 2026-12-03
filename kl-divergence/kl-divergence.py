import numpy as np

def kl_divergence(p: list, q: list, eps: float = 1e-12) -> float:

    p=np.asarray(p,dtype=float)
    q=np.asarray(q,dtype=float)
    positive=p>0

    ratio=p[positive]/np.clip(q[positive],eps,None)

    ans=np.sum(p[positive]*np.log(ratio))

    return ans