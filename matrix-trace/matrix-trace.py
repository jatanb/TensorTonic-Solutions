import numpy as np

def matrix_trace(A: list) -> float:

    ans=0
    for i in range(len(A)):
        for j in range(len(A[0])):
            if i==j:
                ans+=A[i][j]

    return ans