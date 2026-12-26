list=[35,86,10,67,40]
number=int(input("enter a number"))
count=0
for i in list:
    if i>number:
      count=count+1
print("count:",count)
