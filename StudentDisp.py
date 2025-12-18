def display_records():
    try:
        with open("students.txt", "r") as f:
            print("\n--- Student Records ---")
            content = f.read()
            if not content:
                print("The file is empty.")
            else:
                print(content)
    except FileNotFoundError:
        print("Error: The file 'students.txt' does not exist.")

display_records()
