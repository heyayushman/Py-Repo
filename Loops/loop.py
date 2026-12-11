#? Loops in Python
#Loops are used to repeat instructions
#There are two types of loops in python
#for loop
#while loop

#? while loop

"""
while condition:
    #some task/ statement
"""
# i = 1
# while i <= 100:
#     print("Hello! ")
#     i += 1

#print a multiplication table of 6

# i = 1
# num = 6
# while i <= 10:
#     print(f"{num} x {i} = {num * i}")
#     i += 1


#print a multiplication table of 6
# num = 5
# for i in range(1, 11):
#     print(f"{num} x {i} = {num * i}")

#------------------------------------------------------------------------------------------------------------------------------------
#! The range() Function
# To loop through a set of code a specified number of times, we can use the range() function,

# The range() function returns a sequence of numbers, starting from 0 by default, and increments by 1 (by default), and ends at a specified number.

"""
for x in range(6):
  print(x)
"""

#? The range() function defaults to 0 as a starting value, however it is possible to specify the starting value by adding a parameter: range(2, 6), which means values from 2 to 6 (but not including 6):
"""Example

for x in range(2, 6):
  print(x) 
"""

#* The range() function defaults to increment the sequence by 1, however it is possible to specify the increment value by adding a third parameter: range(2, 30, 3):

#-------------------------------------------------------------------------------------------------------------------------
#Practice

#print numbers from 100 to 1

# i = 100
# while i >= 1:
#   print(i)
#   i -= 1

#----------------------------------------------------------------------------------------------------------------
#print the elements of the following list using a loop
# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# i = 0
# while i < len(nums):
#   print(nums[i])
#   i += 1

#----------------------------------------------------------------------------------------------------------------
#search for a number x in this tuple using a loop

# nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 36)
# x = int(input("Enter a number to search: "))
# found = False

# i = 0
# while i < len(nums):
#   if(x == nums[i]):
#     print(f"Number found at index {i}: {nums[i]}")
#     found = True
#     # break
#   i += 1
# if not found:
#   print("Number not found ...!")

"""
# # for loop with enumerate (gives index and value together)
# for i, n in enumerate(nums):
#     if n == x:
#         print(f"Number found at index {i}")
#         break
# else:
#     print("Number not found")

# # no loop at all, using what you know from earlier lectures
# if x in nums:
#     print(f"Number found at index {nums.index(x)}")
# else:
#     print("Number not found")

"""

