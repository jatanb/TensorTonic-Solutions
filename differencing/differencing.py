def differencing(series: list, order: int) -> list:
    ans=list(series)
    
    for i in range(order):

        ans=[ans[j]-ans[j-1] for j in range(1,len(ans))]

    return ans

        