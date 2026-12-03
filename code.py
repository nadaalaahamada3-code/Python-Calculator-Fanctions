def add(num1, num2):
    return num1 + num2
print(add(50,60))

def subtract(num1, num2):
     return num1 - num2
print(subtract(80,60)) 

def multiply(num1, num2):
     return num1 * num2
print(multiply(3,9))

def divide(num1, num2):
     return num1 / num2
print(divide(10,2))

def pow(num1, num2):
     return num1 ** num2
print(pow(10,2))

def modulus(num1, num2):
     return num1 % num2
print(pow(17,2))


operation = input("choose: ")
num1 = float(input("Enter The First Numer: "))
num2 = float(input("Enter The Second Numer: "))
if operation == "1":
     result = add(num1, num2)
     print("Result:", result )
elif operation == "2":
     result = subtract(num1, num2)
     print("Result:", result )
elif operation == "3":
     result = multiply(num1, num2)
     print("Result:", result )
elif operation == "4":
     result = divide(num1, num2)
     print("Result:", result )
elif operation == "5":
     result = pow(num1, num2)
     print("Result:", result )
elif operation == "6":
     result = modulus(num1, num2)
     print("Result:", result )
else:
     print("Invalid Operation!")
