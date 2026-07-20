employees = []


def add_employee():
    emp_id = int(input("Enter Employee ID: "))

    for emp in employees:
        if emp[0] == emp_id:
            print("Employee ID already exists.")
            return

    name = input("Enter Employee Name: ")
    dept = input("Enter Department: ")

    n = int(input("Enter Number of Projects: "))
    projects = []

    for i in range(n):
        project = input("Enter Project Name: ")
        projects.append(project)

    employees.append((emp_id, name, dept, projects))
    print("Employee Added Successfully.")


def view_employees():
    for emp in employees:
        print("\nEmployee ID :", emp[0])
        print("Name        :", emp[1])
        print("Department  :", emp[2])
        print("Projects    :", ", ".join(emp[3]))
        print("----------------------------------")


def assign_project():
    emp_id = int(input("Enter Employee ID: "))
    project = input("Enter New Project Name: ")

    for emp in employees:
        if emp[0] == emp_id:
            emp[3].append(project)
            print("Project Assigned Successfully.")
            return

    print("Employee not found.")


def remove_project():
    emp_id = int(input("Enter Employee ID: "))
    project = input("Enter Project Name: ")

    for emp in employees:
        if emp[0] == emp_id:
            if project in emp[3]:
                emp[3].remove(project)
                print("Project Removed Successfully.")
            else:
                print("Project not found.")
            return

    print("Employee not found.")


def search_employee():
    emp_id = int(input("Enter Employee ID: "))

    for emp in employees:
        if emp[0] == emp_id:
            print("\nEmployee ID :", emp[0])
            print("Name        :", emp[1])
            print("Department  :", emp[2])
            print("Projects    :", ", ".join(emp[3]))
            return

    print("Employee not found.")


def multiple_projects():
    print("\nEmployees Working on More Than 2 Projects\n")

    found = False

    for emp in employees:
        if len(emp[3]) > 2:
            print("Name :", emp[1])
            print("Projects :", len(emp[3]))
            print("----------------------")
            found = True

    if found == False:
        print("No Employee Found.")


def department_count():
    departments = []

    for emp in employees:
        if emp[2] not in departments:
            departments.append(emp[2])

    print()

    for dept in departments:
        count = 0

        for emp in employees:
            if emp[2] == dept:
                count += 1

        print(dept, ":", count)


while True:

    print("\n===== Employee Project Management System =====")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Assign New Project")
    print("4. Remove Project")
    print("5. Search Employee")
    print("6. Employees Working on Multiple Projects")
    print("7. Department-wise Employee Count")
    print("8. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        add_employee()

    elif choice == 2:
        view_employees()

    elif choice == 3:
        assign_project()

    elif choice == 4:
        remove_project()

    elif choice == 5:
        search_employee()

    elif choice == 6:
        multiple_projects()

    elif choice == 7:
        department_count()

    elif choice == 8:
        print("Thank You")
        break

    else:
        print("Invalid Choice")