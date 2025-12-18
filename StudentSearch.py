def search_student():
    search_name = input("Enter student name to search: ")
    found = False
    try:
        with open("students.txt", "r") as f:
            for line in f:
                # Strip newline and split by comma to check the name
                record = line.strip().split(",")
                if record[0].lower() == search_name.lower():
                    print(f"Student Found! Name: {record[0]}, Marks: {record[1]}")
                    found = True
                    break
        if not found:
            print("Student not found.")
    except FileNotFoundError:
        print("File not found.")

search_student()
