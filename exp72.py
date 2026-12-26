list=[10,20,30,40,50]
list1=[60,10,70,80,30,90,100]
result=[]
for i in list + list1:
    if i not in result:
        result.append(i)
print(result)

