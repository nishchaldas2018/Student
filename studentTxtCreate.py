def create_file():
    with open("students.txt", "w") as f:
        n = int(input("Enter number of students: "))
        for i in range(n):
            name = input(f"Enter name of student {i+1}: ")
            marks = input(f"Enter marks of student {i+1}: ")
            # Each record is stored as a comma-separated line
            f.write(f"{name},{marks}\n")
    print("File 'students.txt' created successfully.")

create_file()
