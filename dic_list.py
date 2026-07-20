def add_university(u_id, student_list):
    if u_id in universities:
        print(f"University with ID {u_id} already exists.")
    else:
        universities[u_id] = student_list
        print(f"University with ID {u_id} added successfully.")

def view_all_universities():
    if not universities:
        print("No universities found.")
    else:
        for u_id, students in universities.items():
            print(f"University ID: {u_id}, Students: {students}")

def add_student_to_university(u_id, student_id, student_name, age, branch):
    if u_id in universities:
        for k, val in universities[u_id].items():
            if k == student_id:
                print(f"Student with ID {student_id} already exists in University ID {u_id}.")
                return
            
        universities[u_id][student_id] = [student_name, age, branch]  
        print(f"Student added to University ID {u_id}.")
        
    else:
        print(f"No university found with ID {u_id}.")
universities = {}

while True:
    print("\n================================================================")
    print("1) Add University\n2) View All Universities\n3) Add Student to University\n4) Exit")
    choice = int(input("Enter Your Choice: "))
    
    if choice == 1:
        u_id = int(input("Enter University ID: "))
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