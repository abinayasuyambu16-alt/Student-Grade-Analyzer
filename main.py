
# Student Grade Analyzer Using Python

def analyze_student():

    name = input("Enter Student Name: ")

    subjects = ["Tamil", "English", "Maths",
                "Science", "Computer"]

    marks = []

    for subject in subjects:
        mark = int(input("Enter " + subject + " Marks: "))
        marks.append(mark)

    total = sum(marks)
    average = total / 5

    if any(mark < 35 for mark in marks):
        result = "Fail"
        grade = "F"

    else:
        result = "Pass"

        if average >= 90:
            grade = "A"
        elif average >= 75:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"
        else:
            grade = "E"

    student = {
        "Name": name,
        "Total": total,
        "Average": average,
        "Grade": grade,
        "Result": result
    }

    print("\n===== STUDENT REPORT =====")
    print("Student Name:", student["Name"])
    print("Total Marks:", student["Total"], "/ 500")
    print("Average:", student["Average"])
    print("Grade:", student["Grade"])
    print("Result:", student["Result"])

    print("==========================")

analyze_student()
