import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    a=np.asarray(a,dtype=float)
    b=np.asarray(b,dtype=float)
    ans=0

    ans=np.dot(a,b)

    if np.linalg.norm(a)!=0 and np.linalg.norm(b)!=0:

        return ans/(np.linalg.norm(a)*np.linalg.norm(b))
        

    return 0