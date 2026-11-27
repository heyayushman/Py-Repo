#conditional statements

# if-elif-else

# age = int(input("Enter your age: "))
# if(age > 0):
#     if(age >= 18):
#         print("Eligible to vote...!")
#     else:
#         print("Not eligible to vote")
# else:
#     print("Enter a valid number....!!")


# marks = 65
# if(marks >= 90):
#     print("Grade A")
# elif(marks >= 80 and marks < 90):
#     print("Grade B")
# elif(marks >= 70 and marks < 80):
#     print("Grade C")
# else:
#     print("Grade D")

# light = "yellow"

# if(light == "red"):
#     print("STOP")
# elif(light == "yellow"):
#     print("LOOK")
# elif(light == "green"):
#     print("GO")


#1. Write a python program to perform arithmetic operations such as addition, subtraction, multiplication, and division based on user input:

# num1 = float(input("Enter first num: "))
# num2 = float(input("Enter second num: "))

# op = input("Enter any operator to perform calculation (+, -, *, /, %): ")

# if(op == '+'):
#     print(f"Sum: {(num1 + num2):.2f}")
# elif(op == '-'):
#     print(f"Sum: {(num1 - num2):.2f}")
# elif(op == '*'):
#     print(f"Sum: {(num1 * num2):.2f}")
# elif(op == '/'):
#     if(num2 <= 0):
#         print("Not divisible by zero..!")
#     else:
#         print(f"Sum: {(num1 / num2):.2f}") 
# elif(op == '%'):
#     if(num2 <= 0):
#         print("Not divisible by zero..!")
#     else:
#         print(f"Sum: {(num1 % num2):.2f}") 
# else:
#     print("Enter valid operator")


# match op:
#     case '+':
#         print(f"Sum: {(num1 + num2):.2f}")
#     case '-':
#         print(f"Sum: {(num1 - num2):.2f}")
#     case '*':
#         print(f"Sum: {(num1 * num2):.2f}")
#     case '/':
#         if(num2 == 0):
#             print("Division is not possible with zero !")
#         else:
#             print(f"Sum: {(num1 / num2):.2f}")
#     case '%':
#         if(num2 == 0):
#             print("Division is not possible with zero !")
#         else:
#             print(f"Sum: {(num1 % num2):.2f}")


#2. Check whether the number is even or odd
# num = int(input("Enter a number: "))

# if(num > 0):
#     if(num % 2 == 0):
#         print("Number is positive even")
#     else:
#         print("Number is positive odd")
# elif(num < 0):
#     if(num % 2 == 0):
#         print("Number is negative even")
#     else:
#         print("Number is negative odd")
# else:
#     print("Number is zero")



#3. Find the greatest of three numbers

# a = 55
# b = 55
# c = 100

# if(a == b and b == c):
#     print(f"Numbers are same")
# elif(a >= b and a >= c):
#     print(f"First number is largest: {a}")
# elif(b >= a and b >= c):
#     print(f"Second number is largest: {b}")
# else:
#     print(f"Third number is largest: {c}")

#? largest of four number
a = 55
b = 55
c = 55
d = 55
if(a == b and b == c and a == d):
    print("Numbers are same")
elif(a >= b and a >= c and a >= d):
    print(f"First number is largest: {a}")
elif(b >= a and b >= c and b >= d):
    print(f"Second number is largest: {b}")
elif(c >= a and c >= b and c >= d):
    print(f"Third number is largest: {c}")
else:
    print(f"Fourth number is largest: {d}")


#Check if a number is a multiple of 7 or not

# num = int(input("Enter a number: "))

# if(num != 0 and num % 7 == 0):
#     print("Number is a multiple of 7...!")
# else:
#     print("Not multiple of 7")