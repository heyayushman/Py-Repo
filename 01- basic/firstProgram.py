# print("Welcome to Python to programming...", "And have some code !");
# print(23+35);
# print("Sum: ", 23+35);

# name = "Guido";
# age = 45;
# salary = 23550.00;

# print("My name is", name, "\nI am", age, "year old", "\nand my salary is", salary);




# print(type(name))
# print(type(age))
# print(type(salary))


# Single line comment

"""
print("Multiline comment")
"""


#? arithmetic operator

a = 6;
b = 5;
# a + b
# a - b
# a / b
# a * b

#? relational operator
# a < b
# a > b
# a == b
# a != b

#? Assignment operator
# c = 8
# c += 2
# c -= 9

#Logical operator

print(not False)
print(not a > b)


val1 = True
val2 = True

#both condition must be true for 'and' 
print("Output:", val1 and val2)

#anyone condition must be true for 'or'
print("Output:", (a == b) or val2)



#? input() is used to take user input
#? the values received from input() is always a str
#* int(input()): to take integer values
#* float(input()): to take float values

name = input("Enter your name: ")

age = int(input("Enter your age: "));

marks = float(input("Enter marks: "))

print("Welcome: ",name)
print("Age: ", age);
print("Marks:", marks)


