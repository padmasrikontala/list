list=[10,20,40,10,80,40]
result=[]
for i in list:
    if i not in result:
        result.append(i)
print(result)