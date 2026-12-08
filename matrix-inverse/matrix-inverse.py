import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    a=np.asarray(A,dtype=float)

    if np.linalg.det(a)==0:
        return None

    return np.linalg.inv(a)