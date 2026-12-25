def binning(values: list, num_bins: int) -> list:

    w=(max(values)-min(values))/num_bins
    ans=[]

    for i in values:
        if w!=0:
         ans.append(min((i-min(values))//w , num_bins-1))
        else:
            ans.append(0)

    return ans
        