student_marks={
    "Alice": 85,
    "Bob": 92,
    "Charlie": 70,
    "john": 88,
    "Eve": 95,
    "ravi": 78
}

try:
    student_name= input("Enter the student's name: ")
    print("Fetching marks...")
    if student_name in student_marks:
        print(f"{student_name}'s marks: {student_marks[student_name]}")
    else:
        raise KeyError
except KeyError:
    print("Student not found in the records.")
except Exception as e:
    print(f"An error occurred: {e}")