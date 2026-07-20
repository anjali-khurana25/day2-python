def search(name):
    for i in students:
        if i[1] == name:
            print(f"Student found: {i}")
            return
    print("Student not found.")

    
def insert(pos, name):
    for i in range(len(students)):
        if i == pos:
            print(f"student already exists at position {pos}.")
            return
    students.insert(pos, name)
    print(f"Student {name} inserted at position {pos}.")
    
def display():
    if len(students) != 0:
        for i in students:
            print(i, end = " ")
    else:
        print("student do not exisra")
students = ()
