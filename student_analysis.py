# Variable declaration and Data types
student_name = "Bashiru Mustapha"
matric_number = "22/15CI063"
age = 23
cppa = 5.0
is_active = True
courses_registered = ["RIS 311", "RIS 321", "RIS 322", "RIS 335", "ARA 333", "GSE 301", "GNS 311", "RCS 345"]
grades = {
    "RIS 311": "A", 
    "RIS 321": "A", 
    "RIS 322": "A", 
    "RIS 335": "B", 
    "ARA 333": "A", 
    "GSE 301": "A", 
    "GNS 311": "A", 
    "RCS 345": "A"
    }


# Storage of students data
students_names = ["Mustapha", "Ahmed", "Mubarak", "Adam", "Aliameen"]

students_profiles = {
    "Mustapha":{
        "matric_number": "22/15CI063",
        "age": 23,
        "cppa": 4.8,
        "is_active": True,
        "courses_registered": ["RIS 311", "RIS 321", "RIS 322", "RIS 335", "ARA 333", "GSE 301", "GNS 311", "RCS 345"],
        "grades": {"RIS 311": "A", "RIS 321": "A", "RIS 322": "A", "RIS 335": "B", "ARA 333": "A", "GSE 301": "A", "GNS 311": "A", "RCS 345": "A"},
        "department_info": ("Department of Religions", "Faculty of Arts and Humanities")
    },
    "Ahmed":{
        "matric_number": "20/30GD078",
        "age": 24,
        "cppa": 4.8,
        "is_active": True,
        "courses_registered": ["MEE 411", "MEE 421", "MEE 422", "MEE 435", "STA 433", "MAT 401", "CHE 411", "MEE 445"],
        "grades": {"MEE 411": "A", "MEE 421": "A", "MEE 422": "A", "MEE 435": "B", "STA 433": "A", "MAT 401": "A", "CHE 411": "A", "MEE 445": "A"},
        "department_info": ("Department of Mechanical engineering", "Faculty of Engineering")
    },
    "Mubarak":{
        "matric_number": "24/15CJ033",
        "age": 21,
        "cppa": 5.0,
        "is_active": True,
        "courses_registered": ["RIS 311", "RIS 321", "RIS 322", "RIS 335", "ARA 333", "GSE 301", "GNS 311", "RCS 345"],
        "grades": {"RIS 311": "A", "RIS 321": "A", "RIS 322": "A", "RIS 335": "A", "ARA 333": "A", "GSE 301": "A", "GNS 311": "A", "RCS 345": "A"},
        "department_info": ("Department of Religions", "Faculty of Arts and Humanities")
    },
    "Adam":{
        "matric_number": "22/25Ck061",
        "age": 20,
        "cppa": 4.0,
        "is_active": True,
        "courses_registered": ["CIS 311", "CIS 321", "CIS 322", "CIS 335", "ARA 333", "GSE 301", "GNS 311", "MAT 345"],
        "grades": {"CIS 311": "B", "CIS 321": "B", "CIS 322": "B", "CIS 335": "B", "ARA 333": "B", "GSE 301": "B", "GNS 311": "B", "MAT 345": "B"},
        "department_info": ("Department of Computer science", "Faculty of Communication and Information science")
    },
    "Aliameen":{
        "matric_number": "21/35JU045",
        "age": 19,
        "cppa": 3.0,
        "is_active": True,
        "courses_registered": ["PHY 311", "CHE 321", "CHE 322", "CHE 335", "PHY 333", "GSE 301", "GNS 311"],
        "grades": {"PHY 311": "C", "CHE 321": "C", "CHE 322": "C", "CHE 335": "C", "PHY 333": "C", "GSE 301": "C", "GNS 311": "C"},
        "department_info": ("Department of Chemistry", "Faculty of Physical and Life Science")
    }
}

unique_courses = {
    "RIS", 
    "ARA", 
    "CIS", 
    "MEE", 
    "GSE", 
    "RCS", 
    "GNS", 
    "PHY", 
    "CHE", 
    "MAT", 
    "STA"
    }

name_input = input("Enter student name: ")
if name_input in students_names:
    students_info = students_profiles[name_input]
    print(f"{name_input}'s student profile:")
    for key, value in students_info.items():
        print(f"{key}: {value}")
else:
    print("student not found.")


# The data processing and data logic
def get_grade(score):
    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 45:
        grade = "D"
    elif score >= 40:
        grade = "E"
    else:
        grade = "F"

    match grade:
        case "A":
            print("Excellent performance!")
        case "B":
            print("Very good!")
        case "C":
            print("Good!")
        case "D":
            print("Fair!")
        case "E":
            print("Pass!")
        case "F":
            print("Failed!")
        case _:
            print("Invalid grade")
    return grade

def input_and_validate():
    try:
        age_str = input("Enter age: ")
        cgpa_str = ("Enter CGPA: ")

        age = int(age_str)
        cgpa = float(cgpa_str)
        
        if 16 <= age <= 20 and 0.0 <= cgpa <= 5.0:
            print("Valid Input!")
        else: 
            print("Age or CGPA out of valid range")

    except ValueError:
            print("Invalid Input! please enter a valid input.")


# Assigmment report
assignment_scores = [12, 10, 15, 8, 2, 20, 5, 8, 3, 4]
top_3 = sorted(assignment_scores, reverse=True)[:3]
print("The top 3 scores:", top_3)

last_5 = assignment_scores[-5:]
print("The last 5 score:", last_5)

every_other = assignment_scores[::2]
print("Every other score:", every_other)


set_pass = {"Mustapha", "Ahmed", "Mubarak", "Adam", "Aliameen"}
set_merit = {"Mustapha", "Ahmed", "Mubarak", "Adam"}

passed_and_merit = set_pass & set_merit
print("Passed and on merit:", passed_and_merit)

all_students = set_pass | set_merit
print("All distinct students:", all_students)

only_passed = set_pass - set_merit
print("Passed but not on merit:", only_passed)


# Console menu
students = [
    {
        "name": "Mustapha", 
        "cgpa": 4.8, 
        "is_active": True, 
        "outstanding_courses": 0
        },
    {
        "name": "Ahmed", 
        "cgpa": 4.8, 
        "is_active": True, 
        "outstanding_courses": 0
        },
    {
        "name": "Mubarak",
        "cgpa": 5.0, 
        "is_active": True, 
        "outstanding_courses": 0
        },
    {
        "name": "Adam", 
        "cgpa": 4.0, 
        "is_active": True, 
        "outstanding_courses": 0
        },
    {
        "name": "Aliameen", 
        "cgpa": 3.0, 
        "is_active": True, 
        "outstanding_courses": 0
        }
]

students_scores = {
    "Mustapha": {
        "RIS 311": 75, 
        "RIS 321": 73, 
        "RIS 322": 88, 
        "RIS 335": 63, 
        "ARA 333": 80, 
        "GSE 301": 71, 
        "GNS 311": 79, 
        "RCS 345": 84
        },
    "Ahmed": {
        "MEE 411": 72, 
        "MEE 421": 80, 
        "MEE 422": 77, 
        "MEE 435": 60, 
        "STA 433": 88, 
        "MAT 401": 72, 
        "CHE 411": 85, 
        "MEE 445": 71
        },
    "Mubarak": {
        "RIS 311": 75, 
        "RIS 321": 73, 
        "RIS 322": 88, 
        "RIS 335": 73, 
        "ARA 333": 80, 
        "GSE 301": 71, 
        "GNS 311": 79, 
        "RCS 345": 84
        },
    "Adam": {
        "CIS 311": 65, 
        "CIS 321": 68, 
        "CIS 322": 63, 
        "CIS 335": 60, 
        "ARA 333": 61, 
        "GSE 301": 66, 
        "GNS 311": 61, 
        "MAT 345": 64
        },
    "Aliameen": {
        "PHY 311": 59, 
        "CHE 321": 51, 
        "CHE 322": 55, 
        "CHE 335": 52, 
        "PHY 333": 57, 
        "GSE 301": 50, 
        "GNS 311": 51}
        }

def view_all_students():
    for student in students:
        print(student)

def add_new_student():
    name = input("Enter name: ")
    cgpa = float(input("Enter CGPA: "))
    is_active = input("Is active? (yes/no): ").lower() == "yes"
    outstanding_courses = int(input("Outstanding courses: "))
    students.append(
        {
        "name": name,
        "cgpa": cgpa, 
        "is_active": True, 
        "outstanding_courses": 0
        }
        )
    print("Student added successfully!")

def check_eligibility():
    for student in students:
        eligible, msg = is_eligible_for_graduation(student)
        print(f"{student['name']}: {msg}")

def find_top_performer():
    top = max(students, key=lambda s: s["cgpa"])
    print("Top performer:", top["name"], "with CGPA:", top["cgpa"])

def students_averages():
    for name, scores in students_scores.items():
        avg = sum(scores.values()) / len(scores)
        print(f"{name}'s average: {avg:.2f}")

def students_and_high_scores():
    print(f"\nStudents who score 70 and above in all courses:")
    for name, scores in students_scores.items():
        if all(score > 70 for score in scores.values()):
            print(name)

def is_eligible_for_graduation(student):
    if student["cgpa"] >= 2.5 and student["outstanding_courses"] == 0 and student["is_active"] == True:
        return True, "Eligible for graduation."
    else:
        return False, "Not eligible."
    
def main_menu():
    while True:
        print("\n1. View all students\n2. Add new student\n3. Check eligibility\n4. Find top performer\n5. Students average score\n6. Students who score more than 70\n7. Exit")
        choice = input("Choose an option: ")
        
        match choice:
            case "1":
                view_all_students()
            case "2":
                add_new_student()
            case "3":
                check_eligibility()
            case "4":
                find_top_performer()
            case "5":
                students_averages()
            case "6":
                students_and_high_scores()
            case "7":
                print("Goodbye!")
                break
            case _:
                print("Invalid option.")
main_menu()


for name, scores in students_scores.items():
    for course, score in students_scores.items():
        if isinstance(score, str):
            try:
                students_scores[name][course] = int(score)
            except ValueError:
                print(f"Invalid score for {name} in {course}: {score}")

 
def detect_type(value):
    match value:
        case int():
            print(f"Type: int | Value:{value}")
        case float():
            print(f"Type: float | Value:{value}")
        case list():
            print(f"Type: list | Length:{len(value)}")
        case dict():
            print(f"Type: dict | Keys:{list(value.keys())}")
        case str():
            print(f"Type: str | Legnth:{len(value)}")
        case _:
            print("Unknown type")






        








        
