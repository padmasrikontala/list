list=[1,2,3,5,7]
target=8
for i in range(len(list)):
 for j in range(i + 1,len(list)):
     if list[i] + list[j] == target:
         print(list[i] , list[j])