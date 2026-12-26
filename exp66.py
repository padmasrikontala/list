list=[-1,-2,-3,0,1,2,3]
for i in range(len(list)):
    for j in range(i + 1,len(list)):
        for k in range(j + 1,len(list)):
            if list[i] + list[j] + list[k] == 0:
                print(list[i],list[j],list[k])
