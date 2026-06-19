# Function to calculate grade
def calculate_grade(marks):

    if marks >= 9:
        return "A"

    elif marks >= 7.5:
        return "B"

    elif marks >= 6.0:
        return "C"

    elif marks >= 4.0:
        return "D"

    else:
        return "Fail"


# Take input from user
name = input("Enter student name: ")
marks = float(input("Enter marks (0-10): "))

# Calculate grade
grade = calculate_grade(marks)

# Display result
print("\n----- Result -----")
print("Student Name:", name)
print("Marks:", marks)
print("Grade:", grade)
