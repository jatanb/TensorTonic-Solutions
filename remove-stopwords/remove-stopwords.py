def remove_stopwords(tokens: list, stopwords: list) -> list:

    ans=[]

    for i in tokens:
        if i not in stopwords:
            ans.append(i)

    return ans