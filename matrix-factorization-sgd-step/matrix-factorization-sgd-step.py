import numpy as np

def matrix_factorization_sgd_step(U: list, V: list, r: float, lr: float, reg: float) -> list:
    u=np.asarray(U,dtype=float)
    v=np.asarray(V,dtype=float)

    error=r-np.dot(u,v)

    u_d=np.add(u,lr*(error*v - reg*u))
    v_d=np.add(v,lr*(error*u - reg*v))

    return [u_d,v_d]