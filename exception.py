
try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: You cannot divide by 0")

except ValueError:
    print("Enter a valid number")

print("Program continues...")


try:
    x = int(input("Enter a number: "))
    y = 10 / x
    print("Result:", y)

except ZeroDivisionError:
    print("Error: Division by zero")

except ValueError:
    print("Error: Invalid input")




try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Oops!")

else:
    print("You entered:", num)



try:
    file = open("data.txt", "r")
    read_data = file.read()
    print(read_data)

except FileNotFoundError:
    print("File not found")

finally:
    print("Execution completed")
age=int(input("Enter age: "))
if age<18:
    raise Exception("Age must be atleast 18! ")
def get_number(prompt):
    while True:
        try:
            value=int(input(prompt))
            return value
        except ValueError:
            print("Invalid number.Try again!")
        num1=get_number("Enter first number: ")
        num2=get_number("Enter second number: ")
        try:
            res=num1/num2
        except ZeroDivisionError:
            print("Error:cannot divide by zero.")
        else:
            print("Division Result: ",res)
        finally:
            print("Execution done")





