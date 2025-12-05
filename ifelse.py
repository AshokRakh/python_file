list=[]
students=input("Enter student name:")
math=int(input("Math"))
english=int(input("Science"))
Geography=int(input("Geography"))
Physics=int(input("physics"))
Chemicals=int(input("Chemicals"))
total=math+english+Geography+Physics+Chemicals
print(total)
percentage=total/500*100
print(percentage)
a=percentage
if a>90:
    print("The grade of the student is A++")
elif a<=90 and a>=75:
    print("The grade of the student is B++")
elif a<75 and a>50:
    print("The grade of the student is C++")

else:
    print("failed")

list.append("students name=")
list.append(students)
list.append("percentage=")
list.append(percentage)
print(list)


#if else statement
marks=int(input("enter your marks:"))
if marks<50:
    print("you are failed")
else:
    print("you are pass")

#