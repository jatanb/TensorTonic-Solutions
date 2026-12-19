import numpy as np

def bag_of_words_vector(tokens: list, vocab: list) -> np.ndarray:
    ans=[]

    for i in vocab:
        ans.append(tokens.count(i))

    return ans