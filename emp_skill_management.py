def add_employee(emp_id, emp_name, emp_skill):
    if emp_id in employee:
        print(f"Employee with ID {emp_id} already exists.")
    else:
        employee[emp_id] = {"name": emp_name, "skills": emp_skill}
        print(f"Employee with ID {emp_id} added successfully.")

def view_all_employees():
    if not employee:
        print("No employees found.")
    else:
        for emp_id, details in employee.items():
            print(f"ID: {emp_id}, Name: {details['name']}, Skills: {details['skills']}")

def search_employee(emp_id):
    if emp_id in employee:
        details = employee[emp_id]
        print(f"ID: {emp_id}, Name: {details['name']}, Skills: {details['skills']}")
    else:
        print(f"No employee found with ID {emp_id}.")

employee = {}

while True:
    print("\n================================================================")
    print("1) Add Employee\n2) View All Employees\n3) Search Employee\n4) Exit")
    choice = int(input("Enter Your Choice: "))
    
    if choice == 1:
        emp_id = int(input("Enter Employee ID: "))
        emp_name = input("Enter Employee Name: ")
        emp_skill = input("Enter Employee Skills (comma-separated): ").split(',')
        add_employee(emp_id, emp_name, emp_skill)
    elif choice == 2:
        view_all_employees()
    elif choice == 3:
        emp_id = int(input("Enter Employee ID to search: "))
        search_employee(emp_id)
    elif choice == 4:
        break
    else:
        print("Invalid choice. Please try again.")