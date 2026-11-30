import numpy as np

def euclidean_distance(x: list, y: list) -> float:

    ans=0

    for i in range(len(x)):
        ans+=(x[i]-y[i])**2

    return ans**0.5