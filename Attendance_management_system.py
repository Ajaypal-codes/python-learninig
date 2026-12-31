"""
Attendance Management System
Develop a program for recording student attendance.
The program must accept attendance information for multiple students and calculate

Total working days
Days attended
Attendance percentage
Eligibility status
The program shall display a suitable report for each student
"""
print("_________________________________________________")

Student_name =int(input("Enter the number of student :"))
name =input("Enter the name of student:")
Roll_no =input("Enter the roll number of student 1:")

for i in range(1,Student_name+1):
    print("Data of student :",i)
    print(" ____________________________________")

    total_working_days =int(input("Enter the total working days:"))

    days_attend =int(input("Enter the days the student present :"))
    
    Attendance_percentage =(days_attend/total_working_days)*100
    
    print("The total attendance of student :",Attendance_percentage,"%")

    if Attendance_percentage>=70:
       print("The student is eligibile for exam: ")
       print("_________________________________________")
    else:
         print("The student is not eligible for exam :")