import numpy as np

def reparameterized_sample(mean: np.ndarray, log_variance: np.ndarray, noise: np.ndarray) -> np.ndarray:
    ans=[]

    std=np.sqrt(np.exp(log_variance))

    ans=np.add(mean,np.multiply(std,noise))

    return ans.astype(np.float64)