#break and continue

#? break: it is used to terminate the loop when encountered
# i = 1
# while i <= 10:
#     print(i)
#     if i == 5:
#         break
#     i += 1

# print("End of the loop statement")

#? continue: it is used to  terminate execution in the current iteration and continue execution of the loop with the next iteration

# i = 1
# while i <= 10:
#     if i == 5:
#         i += 1
#         continue
#     print(i)
#     i+=1 


#! Practice -------------------------------------------------------------------------------------------------
# my_list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# for item in my_list:
#     print(item)

# vegetable_list = ["tomato", "chilli", "potato", "onion", "cabbage", "gourd"]

# for veg in vegetable_list:
#     print(veg)

# str = "hello world!"
# for s in str:
#     print(str)
# else:
#     print("loop ended")

#2. Search for a number x in this tuple using loop

# nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 36)
# x = int(input("Enter a number to find: "))
# i = 0
# # found = False
# for num in nums:
#     if(num == x):
#         print("Number found at index: ", i)
#     i += 1
    

#----------------------------------------------------------------------------------------------------------------

#! range():
# Range function returns a sequence of numbers, starting from 0 by default, and increments by 1 (by default), and stops before a specified number.

# range(start?. stop, step?)

# for el in range(5):
#     print(el)

# print("-----------------------")

# for el in range(1, 5):
#     print(el)

# print("-----------------------")

# for el in range(1, 5, 2):
#     print(el)

# print("-----------------------")


#Output 
# 0
# 1
# 2
# 3
# 4
# -----------------------
# 1
# 2
# 3
# 4
# -----------------------
# 1
# 3
# -----------------------

#print number from 1 to 100

# for i in range(1, 101):
#     print(i) 


#print number from 100 to 1

# for i in range(100, 0, -1):
#     print(i) 

#print a multiplication table of a number n
# num = int(input("Enter a number: "))
# for i in range(1, 11): 
#     print(num, "*", i, "=", num*i)

#------------------------------------------------------------------------------------------------------

#! pass statement
# pass is a null statement that does nothing. It is used as a placeholder for future code.

# for el in range(10):
#     pass #there is no task to be completed inside this for loop, pass statement is used

# if i > 5:
#     pass

# print("Hello World")

#---------------------------------------------------------------------------------------

#Practice
#write a program to find the first n numbers (using while)
# n = 5
# i = 1
# total = 0
# while i <= n:
#     total += i
#     i += 1

# print("Sum: ", total)

#----------------------------------------------------------------------------------------

#sum using for-loop

# for i in range(n + 1):
#     total += i

# print("Sum: ", total)

#--------------------------------------------------------------------------------------

#write a program to find the factorial of first n numbers (using for)
# num = 5
# fact = 1
# for i in range(1, num + 1):
#     fact *= i

# print("Factorial:", fact)

#------------------------------------------------------------------------------------
#using while-loop
# i = 1
# while i <= num:
#     fact *= i
#     i += 1

# print("Factorial: ", fact)