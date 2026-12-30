try:
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

except ValueError:
    print("Error: Invalid input for marks")

else:
    print("Student Name:", name)
    print("Student Marks:", marks)

finally:
    print("Program completed")