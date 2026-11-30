students = []
choice = "Yes"
while choice == "Yes":
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    score1 = float(input("Enter first score: "))
    score2 = float(input("Enter second score: "))
    score3 = float(input("Enter third score: "))
    student = {
    "first_name":first_name,
    "last_name":last_name,
    "scores":[score1,score2,score3]
    }
    students.append(student)
    choice = input("Do you want to add a student? (Yes / No): ")
    print("================================")
    print("         STUDENT REPORT")
    print("================================")

for student in students:
    scores = student["scores"]
    total = sum(scores)
    count = len(scores)
    average = total / count
    student["average"] = average
    if average >= 10:
        status = "Passed"
    else:
        status = "Failed"
    student["status"] = status
    print("Name:", student["first_name"], student["last_name"])
    print("Scores:", student["scores"])
    print("Average:", student["average"])
    print("Status:", student["status"])
    print("-----------------------------------")
