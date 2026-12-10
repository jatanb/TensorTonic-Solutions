import numpy as np

def auc(fpr: list, tpr: list) -> float:
    ans=0

    for i in range(len(fpr)-1):
        ans+=(float(fpr[i+1]-fpr[i])*float((tpr[i]+tpr[i+1])/2))


    return ans