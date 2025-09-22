#Assigning grades based on marks.

marks = int(input("Enter your marks (0-100)",))

if marks >=90 and marks <=100:
    grade = "A"
elif marks >=75 and marks <90:
    grade = "B"
elif marks >=60 and marks <75:
    grade = "c"
elif marks >=50 and marks <60:
    grade = "D"
else:
    marks <50
    grade = "F"

print ("Your grade is:", grade)
