list=[10,20,20,30,40,50]
list1=[10,20,30,70,10]
result=[]
temp=list1.copy()
for i in list:
    if i in temp:
        result.append(i)
        temp.remove(i)
print(result)