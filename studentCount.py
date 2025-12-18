def count_lines():
    try:
        with open("students.txt", "r") as f:
            lines = f.readlines()
            print(f"Total student records: {len(lines)}")
    except FileNotFoundError:
        print("File not found.")

count_lines()
