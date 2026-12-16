import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    pmf=[]
    for i in x:
        if i==0:
            pmf.append(1-p)
        else:
            pmf.append(p)

    varience=p*(1-p)

    return {"pmf": pmf, "mean": p, "variance": varience}

    