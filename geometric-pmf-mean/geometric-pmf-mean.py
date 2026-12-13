import numpy as np

def geometric_pmf_mean(k: list, p: float) -> dict:
    ans=[]

    for i in k:
        ans.append(((1-p)**(i-1))*p)

    

    return { "pmf": ans, "mean": 1/p }
        