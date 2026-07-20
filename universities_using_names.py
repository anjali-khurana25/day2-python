def add_university(u_name, student_list):
    if u_name in universities:
        print(f"University with name {u_name} already exists.")
    else:
        universities[u_name] = student_list
        print(f"University with name {u_name} added successfully.")

def view_all_universities():
    if not universities:
        print("No universities found.")
    else:
        for u_name, students in universities.items():
            print(f"University Name: {u_name}, Students: {students}")

def add_student_to_university(u_name, student_id, student_name, age, branch):
    if u_name in universities:
        for k, val in universities[u_name].items():
            if k == student_id:
                print(f"Student with ID {student_id} already exists in University Name {u_name}.")
                return
            
        universities[u_name][student_id] = [student_name, age, branch]  
        print(f"Student added to University Name {u_name}.")
        
    else:
        print(f"No university found with name {u_name}.")
universities = {}

while True:
    print("\n================================================================")
    print("1) Add University\n2) View All Universities\n3) Add Student to University\n4) Exit")
    choice = int(input("Enter Your Choice: "))
    
    if choice == 1:
        u_name = input("Enter University Name: ")
        student_id = input("Enter Student IDs : ")
        student_name = input("Enter Student Name : ")
        age = int(input("Enter Student Age : "))
        branch = input("Enter Student Branch : ")
        student_list = {student_id: [student_name, age, branch]}
        add_university(u_id, student_list)
    elif choice == 2:
        view_all_universities()
    elif choice == 3:
        u_id = int(input("Enter University ID: "))
        student_id = input("Enter Student ID to add: ")
        student_name = input("Enter Student Name : ")
        age = int(input("Enter Student Age : "))
        branch = input("Enter Student Branch : ")
        add_student_to_university(u_id, student_id, student_name, age, branch)
    elif choice == 4:
        break
    else:
        print("Invalid choice. Please try again.")