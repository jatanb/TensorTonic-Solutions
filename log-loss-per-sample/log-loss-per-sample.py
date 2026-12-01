import math

def log_loss(y_true: list, y_pred: list, eps: float = 1e-15) -> list:
    pdes=0
    l=[]

    for i in range(len(y_true)):
        pdes=min(1-eps,max(eps,y_pred[i]))
        
        l.append(-((y_true[i]*math.log(pdes)+(1-y_true[i])*math.log(1-pdes))))
        
    return l

        