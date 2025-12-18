def append_record():
    name = input("Enter new student name to append: ")
    marks = input("Enter marks for the new student: ")
    with open("students.txt", "a") as f:
        f.write(f"{name},{marks}\n")
    print("Record appended successfully.")

append_record()
