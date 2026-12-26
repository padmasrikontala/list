names=[]
marks=[]
n=int(input("enter no of students:"))
for i in range(n):
    name=input("enter student name:")
    mark=int(input("enter student marks:"))
    names.append(name)
    marks.append(mark)
print("\nstudent records")
for i in range(n):
    print(names[i],marks[i])
    avg=sum(marks) / len(marks)
    print("average:",avg)