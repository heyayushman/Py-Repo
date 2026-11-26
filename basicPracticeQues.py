# #? write a program to input 2 number and calculate the sum
# # a = int(input("Enter first number: "));
# # b = int(input("Enter second number: "))
# # sum = a + b
# # print(type(sum), "\nSum:", sum);

# #? Write a program to find the area of a square
# # s = float(input("Enter side of a square: "))
# # area = s ** 2;
# # print("Area of a square:", area)

# #? Write a program to input 2 floating point numbers and print their average

# # num1 = float(input("first number: "));
# # num2 = float(input("second number: "));

# # avg = (num1 + num2)/2;

# # print("Average:", avg)


# #? Write a program to input 2 int values and print True if a is greater than or equal to, if not False

# # a = int(input("Enter first num: "))
# # b = int(input("Enter sec num: "))
# # print(a >= b)

# # if(a >= b):
# #     print("True")
# # else:
# #     print("False")


# #sep controls what comes between each item inside one print()
# print("Python is fun", "Python is fun", "Python is fun", "Python is fun", sep =" - ")

# """
# sep controls what goes between each item inside one print(), where as end controls what is printed after that print() finishes
# """
# print("Python is fun", "Python is fun", "Python is fun", "Python is fun", end = " --- \n")

# #swap
# a = 5
# b = 6
# print(a)
# print(b)
# a, b = b, a
# print(a)
# print(b)


# #6. create variables for name, age, height, and student
# name="Pearl"
# age=12
# height=6
# student=True

# print(name, type(name))
# print(age, type(age))
# print(height, type(height))
# print(student, type(student))


# #7. What will type(5), type(5.0), type("5"), type(True) and type(3+2j) print?
# print(type(5)), print(type(5.0)), print(type("5")), print(type(True)),  print(type(3+2j))

# #8. Convert the string "123" to an int and add 7 to it. What happens if you try "123" + 7? Explain the error.

# num = int("123")
# num += 7
# print(num)

# # print("123" + 7) #TypeError - strings can only concatenate, can't be added str with int

# #9. What is the result of int(3.99), float(5), bool(0), bool("hello"), str(100)?
# print(int(3.99))
# print(float(5))
# print(bool(0))
# print(bool("hello"))
# print(str(100))


# #10. What does bool("") return, and what does bool(" ") return? Why are they different?
# print(bool("")) #empty string as falsy values - False
# print(bool(" ")) #spaces is also value - True

# Part 3: Input
#11. Take your name as input and print Hello, <name>!.

# name = input("Enter name: ")
# print(f"Hello, {name}!")

# #12. Take two numbers from the user and print their sum. (Watch out: input() returns a string, so convert first.)

# num1 = float(input("Enter first num: "))
# num2 = float(input("Enter second num: "))

# total = num1+num2
# print(total)

# #13. Take the radius of a circle and print its area (use 3.14).

# r=float(input("Enter radius: "))
# area=3.14*r**2
# print(area)

# #14. Take the length and breadth of a rectangle and print both the area and perimeter.
# l = float(input("Enter length: "))
# b = float(input("Enter breadth: "))
# area_of_rect = l*b
# print("Area of Rectangle:",area_of_rect)
# peri_of_rect = 2 * (l+b)
# print("Perimeter of Rectangle:",peri_of_rect)

# #15. Take a temperature in Celsius and convert it to Fahrenheit (F = C × 9/5 + 32).

# c = int(input("Enter temp in Celsius: "))
# f = (c * (9/5)) + 32
# print("Temp in Fahrenheit:", f)


#Part 4: Identifiers and keywords
# 16. Which of these are valid variable names? Say why for each one: my_var, 2name, _total, class, first-name, Age, total$.

"""
i) python is a case sensitive language.
ii) the variable names can start with A to Z or a to z
iii) Here, my_var, _total, Age is valid and it can start with underscore. 
iv) first-name, total$ and 2name is not valid 
v) class cannot be a variable because class is a keyword, it cannot be used as a variable name.
"""
# first-name = "Ayushman"   # SyntaxError or NameError
# total$ = 100              # SyntaxError

#17. Print the list of all Python keywords using the keyword module (import keyword, then keyword.kwlist).

# import keyword
# print(keyword.kwlist)
# print(len(keyword.kwlist))

# #18. Are age and Age the same variable in Python? Test it
# """
# age and Age are two different variables in python because python is a case sensitive language, both the variables age and Age refers to two different variables
# """
# age = 20
# Age = 30
# print(age)    # 20
# print(Age)    # 30
# print(age == Age)   # False



# Part 5: Operators
#19.  For a = 17, b = 5, print the result of +, -, *, /, //, %, and **. Note how / differs from //.
# a = 17
# b = 5
# print(a+b) #22
# print(a-b) #12
# print(a*b) # 85
# print(a/b) #3.4 - returns values as float
# print(a//b) #3 - returns value as integer
# print(a%b) #2
# print(a**b) #1419857

# #20. What is the output of 10 / 3, 10 // 3, -10 // 3, 10 % 3, 2 ** 3 ** 2? Predict first, then run it.
# print(10 / 3) #3.33
# print(10 // 3) #3
# print(-10 // 3 # expected -3.33 but i come to know that when the number is negative it floors down the number i.e, -4
# print(10 % 3) #1
# print(2 ** 3 ** 2) # expected 64 but come to know that ** is right-associative, so the result is 512

# #21. Check whether a number entered by the user is even or odd using % (just print True or False for now, since if-statements come in Lecture 2).

# num = float(input("Enter a number: "))
# print(num % 2 == 0)

# #22. Evaluate 5 > 3, 5 == 5.0, 5 != 3, "a" < "b". What types are the results?
# print(5>3, type(5 > 3))
# print(5==5.0, type(5 == 5.0))
# print(5!=3, type(5 != 3))
# print("a"<"b", type("a" < "b"))

# #23. What is the output of True and False, True or False, not True, and 5 > 3 and 2 > 4?
# print(True and False) #False
# print(True or False) #True
# print(not True) #False
# print(5 > 3 and 2 > 4) #False

# #24. Use assignment operators: start with x = 10, then apply x += 5, x -= 3, x *= 2, x //= 4, and print x after each step.

# x = 10
# print(x) #10

# x+=5
# print(x)#15

# x -= 3
# print(x)#12

# x *= 2
# print(x)#24

# x //= 4
# print(x) #6

# #25. What do 5 & 3, 5 | 3, 5 ^ 3, ~5, 5 << 1, 5 >> 1 give? (Convert to binary to verify. You'll recognize these from C and Java.)

# print(5&3) #1
# print(5|3) 
# print(5 ^ 3) 
# print(~5) 
# print(5<<1) 
# print(5>>1) 

# Part 6: Mini programs (combine everything)
#26. Simple interest calculator: take principal, rate, and time as input, then print the interest.
# principal = float(input("Enter principal amount: "))
# rate = float(input("Enter rate of interest: "))
# tenure = float(input("Enter tenure (in years): "))

# simple_interest = (principal * rate * tenure) / 100
# print(f"Simple Interest: {simple_interest:.2f}")

#27. Digit sum: take a 2-digit number and print the sum of its digits using // and %.
# digit = abs(int(input("Enter two digit: ")))
# tens = digit // 10
# ones = digit % 10
# sum_digit = tens + ones
# print(f"Sum of digits: {sum_digit}")

#28. Seconds converter: take a number of seconds and print it as hours, minutes, and seconds.

# total_seconds = int(input("Enter number of seconds: "))
# hour = total_seconds // 3600 
# minute = (total_seconds % 3600) // 60
# seconds = (total_seconds % 3600) % 60 # (total_seconds % 60 ?)

# print(f"{hour:02d}:{minute:02d}:{seconds:02d}")


#29. Average of 3 numbers: take three marks and print their average, rounded to 2 decimals using round().

# mark1 = float(input("Enter mark 1: "))
# mark2 = float(input("Enter mark 2: "))
# mark3 = float(input("Enter mark 3: "))

# avg_marks = round((mark1 + mark2 + mark3) / 3, 2)

# print(avg_marks)

#30. Bill splitter: take a total bill and the number of people, then print how much each person pays.
# total_bill = float(input("Enter total bill: "))
# num_of_people = int(input("Enter no of people: "))

# per_person = round(total_bill / num_of_people, 2)
# print(f"Each person pays: ₹{per_person:.2f}")

# print(per_person * num_of_people)