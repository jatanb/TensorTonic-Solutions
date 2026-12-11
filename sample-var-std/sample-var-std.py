import numpy as np

def sample_var_std(x: list) -> dict:

    var=0
    for i in range(len(x)):
        var+=(x[i]-(sum(x)/len(x)))**2

    d={"variance":var/(len(x)-1) , "standard_deviation":(var/(len(x)-1))**0.5}
    return d

    
        
    