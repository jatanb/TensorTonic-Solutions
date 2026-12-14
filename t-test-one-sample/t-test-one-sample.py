import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    x_mean=sum(x)/len(x)

    s=0
    for i in range(len(x)):
        s+=(x[i]-x_mean)**2

    s=s/(len(x)-1)

    s=s**0.5

    if s==0 and x_mean==mu0:
        return 0    

    return (x_mean-mu0)/(s/len(x)**0.5) if s!=0 else float("inf")