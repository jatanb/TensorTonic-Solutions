def frequency_encoding(values: list) -> list:
    ans=[]

    for i in values:
        ans.append(float(values.count(i)/len(values)))

    return ans