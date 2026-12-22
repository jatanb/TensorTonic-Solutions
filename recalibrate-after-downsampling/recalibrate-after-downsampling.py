import numpy as np

def recalibrate_after_downsampling(p: list, negative_keep_rate: float) -> np.ndarray:
    ans=[]

    for i in p:
        ans.append(i/(i+((1-i)/negative_keep_rate)))

    return ans
