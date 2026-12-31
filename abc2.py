try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    c = a / b
    print("Division =", c)

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

except ValueError:
    print("Error: Enter valid numbers")

finally:
    print("Program completed")