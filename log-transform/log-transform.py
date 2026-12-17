import math

def log_transform(values: list) -> list:
    ans=[]

    for i in values:

        ans.append(math.log(1+i))

    return ans