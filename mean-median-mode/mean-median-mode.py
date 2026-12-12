from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    x=np.asarray(x,dtype=float)

    mean=np.mean(x)
    med=np.median(x)

    g=Counter(x)

    mode=max(g,key=g.get)
    
    return {"mean": mean, "median": med, "mode": mode}