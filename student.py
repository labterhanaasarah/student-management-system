print("\n======== STUDENT MANAGEMENT SYSTEM ========\n")

student_list = []

def add_student():
    student = {
        "name": input("enter the name: "),
        "age": int(input("enter the age: ")),
        "grade": float(input("enter the grade: ")),
        "id": int(input("enter your id: "))
    }
    student_list.append(student)
    print("student added successfully")

def view_students():
    if len(student_list) == 0:
        print("no students yet")
    else:
        for s in student_list:
            print("\nname:", s["name"])
            print("age:", s["age"])
            print("grade:", s["grade"])
            print("id:", s["id"])

def search_student():
    if len(student_list) == 0:
        print("list is empty")
        return

    n = int(input("enter student id: "))

    for s in student_list:
        if n == s["id"]:
            print(s)
            return

    print("student not found")

def update_grade():
    if len(student_list) == 0:
        print("list is empty")
        return

    n = int(input("enter student id: "))

    for s in student_list:
        if n == s["id"]:
            s["grade"] = float(input("enter new grade: "))
            print("grade updated")
            return

    print("student not found")

def delete_student():
    if len(student_list) == 0:
        print("list is empty")
        return

    n = int(input("enter student id: "))

    for s in student_list:
        if n == s["id"]:
            student_list.remove(s)
            print("student deleted successfully")
            return

    print("student not found")

def average_grade():
    if len(student_list) == 0:
        print("list is empty")
        return

    total = 0

    for s in student_list:
        total += s["grade"]

    avg = total / len(student_list)
    print("average grade is:", avg)

while True:
    print("\n1. Add student")
    print("2. View students")
    print("3. Search student")
    print("4. Update grade")
    print("5. Delete student")
    print("6. Average grade")
    print("7. Exit")

    choice = int(input("choose option: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        update_grade()
    elif choice == 5:
        delete_student()
    elif choice == 6:
        average_grade()
    elif choice == 7:
        print("goodbye")
        break
    else:
        print("invalid choice")