import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:


    pmf=(math.exp(-lam)*(lam**k))/math.factorial(k)
    cmf=0
    for i in range(k+1):
        cmf+=(math.exp(-lam)*(lam**i))/math.factorial(i)

    return {"pmf": pmf, "cdf": cmf}