def color_to_grayscale(image: list) -> list:

    ans=[]

    for i in range(len(image)):
        lst=[]
        for j in range(len(image[0])):

            r=image[i][j][0]
            g=image[i][j][1]
            b=image[i][j][2]

            y=0.299*r+0.587*g+0.114*b

            lst.append(y)
        ans.append(lst)

    return ans