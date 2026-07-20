def Display():
    if len(employee) != 0:
        print("List of Employee:")
        for i in employee:
            print(i, end = " ")
    else:
        print("No employee found")

def Add_employee(id, name, sal, desig):
    employee.append([id, name, sal, desig])
    print("employee details added successfully")
    Display()

def View_employee(id):
    for i in employee:
        if i[0] == id:
            print(i)
            return
    print("No id found")

def Search_employee(id):
    for i in employee:
        if i[0] == id:
            print(employee.index(i))
            return
    print("No id found")
employee = []
while True:
    print("\n================================================================")
    print("1) Display\n2) Add employee\n3) view employee\n4) search employee\n10) Exit")
    choice = int(input("Enter Your Choice "))
    if choice == 1:
        Display()
    elif choice == 2:
        id = int(input("enter the id "))
        name = input("Enter the name: ")
        sal = float(input("enter the salary per annum "))
        desig = input("Enter the designation: ")
        Add_employee(id, name, sal, desig)
    elif choice == 3:
        id = int(input("enter the id "))
        View_employee(id)
    elif choice == 4:
        id = int(input("enter the id "))
        Search_employee(id)
    else:
        break