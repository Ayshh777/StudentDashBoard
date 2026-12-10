from dataclasses import dataclass, asdict
from datetime import datetime


# Lambda function
calculate_average = lambda total, count: total / count


# Dataclass
@dataclass
class Student:
    student_id: str
    name: str
    subjects: dict
    study_date: str
    total_hours: float
    average_hours: float
    status: str


# Function to accept valid study hours
def get_hours(subject):

    while True:
        try:
            hours = float(input(f"Enter study hours for {subject}: "))

            if hours < 0:
                print("Hours cannot be negative.")
            else:
                return hours

        except ValueError:
            print("Invalid input! Enter a number.")


# Function to validate date
def get_date():

    while True:
        study_date = input("Enter Date (DD-MM-YYYY): ")

        try:
            datetime.strptime(study_date, "%d-%m-%Y")
            return study_date

        except ValueError:
            print("Invalid date format!")


# Function to calculate study status
def get_status(total):

    if total >= 9:
        return "Good Study Schedule"
    elif total >= 5:
        return "Moderate Study Schedule"
    else:
        return "Increase Study Hours"


# Function to add student
def add_student(students):

    print("\n--- ADD STUDENT DETAILS ---")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    # Check duplicate ID
    for student in students:
        if student.student_id == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    while True:
        try:
            n = int(input("Enter number of subjects: "))

            if n > 0:
                break
            print("Enter at least one subject.")

        except ValueError:
            print("Enter a valid number.")

    subjects = {}

    for i in range(n):

        subject = input(f"Enter Subject {i + 1}: ").strip()

        while not subject or subject in subjects:
            print("Subject name cannot be empty or duplicated.")
            subject = input(f"Enter Subject {i + 1}: ").strip()

        subjects[subject] = get_hours(subject)

    study_date = get_date()

    total = sum(subjects.values())

    average = calculate_average(total, len(subjects))

    status = get_status(total)

    student = Student(
        student_id,
        name,
        subjects,
        study_date,
        total,
        average,
        status
    )

    students.append(student)

    print("\nStudent record added successfully!")


# Function to display one student
def display_student(student):

    print("\nStudent ID:", student.student_id)
    print("Student Name:", student.name)
    print("Study Date:", student.study_date)

    print("\nSubject-wise Study Hours:")

    for subject, hours in student.subjects.items():
        print(subject, ":", hours)

    print("Total Hours:", student.total_hours)
    print("Average Hours:", round(student.average_hours, 2))
    print("Study Status:", student.status)

    print("-" * 50)


# Function to view all students
def view_students(students):

    print("\n--- ALL STUDENT RECORDS ---")

    if not students:
        print("No student records available.")
        return

    for student in students:
        display_student(student)


# Function to search student
def search_student(students):

    student_id = input("\nEnter Student ID to search: ").strip()

    for student in students:

        if student.student_id == student_id:
            print("\nStudent Found!")
            display_student(student)
            return

    print("Student record not found.")


# Function to update study hours
def update_student(students):

    student_id = input("\nEnter Student ID to update: ").strip()

    for student in students:

        if student.student_id == student_id:

            print("\nStudent Found!")

            for subject in student.subjects:
                student.subjects[subject] = get_hours(subject)

            student.total_hours = sum(student.subjects.values())

            student.average_hours = calculate_average(
                student.total_hours,
                len(student.subjects)
            )

            student.status = get_status(student.total_hours)

            student.study_date = get_date()

            print("\nStudent record updated successfully!")
            return

    print("Student record not found.")


# Function to delete student
def delete_student(students):

    student_id = input("\nEnter Student ID to delete: ").strip()

    for student in students:

        if student.student_id == student_id:

            students.remove(student)

            print("Student record deleted successfully!")
            return

    print("Student record not found.")


# Function to display class summary
def class_summary(students):

    if not students:
        print("No student records available.")
        return

    total_students = len(students)

    total_hours = sum(student.total_hours for student in students)

    average_hours = total_hours / total_students

    highest_student = max(
        students,
        key=lambda student: student.total_hours
    )

    print("\n--- CLASS SUMMARY ---")

    print("Total Students:", total_students)
    print("Total Study Hours:", total_hours)
    print("Class Average:", round(average_hours, 2))

    print("\nHighest Study Hours Student:")
    print("Name:", highest_student.name)
    print("Hours:", highest_student.total_hours)


# Function to display good students
def good_students(students):

    result = [
        student.name
        for student in students
        if student.status == "Good Study Schedule"
    ]

    print("\n--- GOOD STUDY SCHEDULE STUDENTS ---")

    if result:
        for name in result:
            print(name)
    else:
        print("No students found.")


# Main function
def main():

    students = []

    while True:

        print("\n" + "=" * 55)
        print("              STUDENT DASHBOARD")
        print("          Student Study Pattern Tracker")
        print("=" * 55)

        print("1. Add Student Details")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student Study Hours")
        print("5. Delete Student Record")
        print("6. Display Class Summary")
        print("7. Display Students with Good Study Schedule")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            class_summary(students)

        elif choice == "7":
            good_students(students)

        elif choice == "8":
            print("\nThank you for using StudentDashBoard!")
            break

        else:
            print("Invalid choice! Please select 1 to 8.")


# Program execution
if __name__ == "__main__":
    main()