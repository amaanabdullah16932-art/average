#take input from ASHUTOSH FOR SUBJECTS
hindi=float(input("enter the marks of subject 1: "))
english=float(input("enter the marks of subject 2: "))
science=float(input("enter the marks of subject 3: "))
history=float(input("enter the marks of subject 4: "))
math=float(input("enter the marks of subject 5: "))
#CALCULATE TOTAL,AVERGAE AND PERCETAGE
total=hindi+english+science+history+math 
average = total / 5
percentage = (total/1000)*100
#COMMENT
print("total marks:",total)
print("average marks:",average)
print("percentage:",percentage,"%")
