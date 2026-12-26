list=[10,0,26,0,38,47,50]
result=[]
for i in list:
   if i  != 0:
       result.append(i)
for i in list:
   if i == 0:
       result.append(i)
print(result)
       