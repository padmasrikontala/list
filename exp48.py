list=[30,-68,-97,79,0]
positive=[]
negative=[]
zero=[]
for i in list:
    if i<0:
       positive.append(i)
    elif i>0:
       negative.append(i)
    else :
       zero.append(i)
print("positive numbers:",positive)
print("negative numbers:",negative)
print("zeros:",zero)
        