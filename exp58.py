list=[10,20,30,40,50]
list1=[10,30,40,60,90]
result=[]
for i in list:
 if i in list1  and i not in result:
    result.append(i)
print(result)

