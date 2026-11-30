# Student Study Pattern Tracker

print("================================")
print("        STUDENT DASHBOARD")
print("================================")

# Accepting number of students
NumberofStudents = int(input("Enter number of students: "))
# Creating an empty list to store all student records
StudentList = []
# Collecting student details
for i in range(NumberofStudents):

    print("\nEnter Details of Student", i + 1)

    StudentID = int(input("Enter Student ID: "))
    StudentName = input("Enter Student Name: ")

    Subject1 = input("Enter Subject 1: ")
    Subject2 = input("Enter Subject 2: ")
    Subject3 = input("Enter Subject 3: ")

    NumofHrsperSubject1 = int(input("Enter study hours for Subject 1: "))
    NumofHrsperSubject2 = int(input("Enter study hours for Subject 2: "))
    NumofHrsperSubject3 = int(input("Enter study hours for Subject 3: "))

    StudyDate = input("Enter Date: ")

    # Calculating total study hours

    TotalHours = (NumofHrsperSubject1 +
                  NumofHrsperSubject2 +
                  NumofHrsperSubject3)

    AverageHours = TotalHours / 3

    # Checking study schedule

    if TotalHours >= 9:
        Status = "Good Study Schedule"
    else:
        Status = "Need to Increase Study Hours"

    # Creating a list for one student's details

    Student = [
        StudentID,
        StudentName,
        Subject1,
        Subject2,
        Subject3,
        NumofHrsperSubject1,
        NumofHrsperSubject2,
        NumofHrsperSubject3,
        StudyDate,
        TotalHours,
        AverageHours,

    ]

    # Adding student record to the main list

    StudentList.append(Student)


# Displaying all student records

print("\n================================")
print("       ALL STUDENT DETAILS")
print("================================")

for Student in StudentList:

    print("\nStudent ID:", Student[0])
    print("Student Name:", Student[1])

    print("Subject 1:", Student[2])
    print("Subject 2:", Student[3])
    print("Subject 3:", Student[4])

    print("Study Hours 1:", Student[5])
    print("Study Hours 2:", Student[6])
    print("Study Hours 3:", Student[7])

    print("Study Date:", Student[8])

    print("Total Study Hours:", Student[9])
    print("Average Study Hours:", Student[10])

    print("--------------------------------")