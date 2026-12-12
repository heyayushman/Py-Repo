#? Part 1: for loops and range()
# 1. Print the numbers from 1 to 10 using a for loop with range().
# for i in range(1, 11):
#     print(i)
"""
1
2
3
4
5
6
7
8
9
10
"""

#------------------------------------------------------------------------------------------

# 2. Predict the output: list(range(5)), list(range(2, 8)), list(range(1, 10, 2)), list(range(10, 0, -2)), list(range(5, 5)).

# print(list(range(5)), list(range(2, 8)), list(range(1, 10, 2)), list(range(10, 0, -2)), list(range(5, 5))) #[0, 1, 2, 3, 4] [2, 3, 4, 5, 6, 7] [1, 3, 5, 7, 9] [10, 8, 6, 4, 2] []


#-----------------------------------------------------------------------------------

# 3. Print the even numbers from 2 to 20 in two ways: with a step in range(), and with an if and %.
# for i in range(2, 21, 2):
#     print(i)

#? using if and %

# for i in range(2, 21):
#     if i % 2 == 0:
#         print(i)


#-----------------------------------------------------------------------------------------------
# 4. Print the numbers from 10 down to 1, then print "Liftoff!" after the loop ends.
# for i in range(10, 0, -1):
#     print(i)

# print("Liftoff!")

#------------------------------------------------------------------------------------------
# 5. Print the multiplication table of a number taken from the user, in the form 5 x 3 = 15.

#using for-loop
# num = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(f"{num} x {i} = {num * i}")

# #using while-loop
# n = int(input("Enter a number: "))
# i = 1
# while i <= 10:
#     print(f"{n} x {i} = {n * i}")
#     i += 1


# 6. Take a string like "python" and print each character on its own line. Then print each character with its index using enumerate().
# word = "python"
# for letter in word:
#     print(letter)

# for i, letter in enumerate(word):
#     print("Character: ", letter, "Index: ", i)
#-------------------------------------------------------------------------------------------------------

#! Part 2: Looping over collections
# 7. Given marks = [78, 92, 65, 88, 71], print each mark, then print the sum using a loop (no sum()).
# marks = [78, 92, 65, 88, 71] 
# total = 0
# for mark in marks:
#     print(mark)
#     total += mark
# print(f"Total marks: {total}")
# print(f"Average: {total / len(marks):.2f}")    # Average: 78.80
# print(sum(marks))

#---------------------------------------------------------------------------------------------

# 8. Find the largest and smallest number in a list using a loop (no max() or min()).
# nums = [78, 92, 15, 8, 35] 
# largest = nums[0]
# smallest = nums[0]

# for num in nums:
#     if(num > largest):
#         largest = num

#     if(num < smallest):
#         smallest = num

# print("Largest: ", largest)
# print("Smallest: ", smallest)


#----------------------------------------------------------------------------------------
# 9. Given the tuple (3, 7, 2, 9, 4), print only the numbers greater than 5.
# my_tup = (3, 7, 2, 9, 4)
# big = []
# for n in my_tup:
#     if(n > 5):
#         big.append(n)

# print(f"Values greater than 5: {big}")


#----------------------------------------------------------------------------------------------
# 10. Given student = {"name": "Ravi", "age": 20, "course": "BCA"}, print every key, then every value, then every key: value pair using items().

# student = {"name": "Ravi", "age": 20, "course": "BCA"}
# # 1. Print every key
# print("--- Keys ---")
# for key in student.keys():
#     print(key)

# # 2. Print every value 
# print("--- Values ---")
# for value in student.values():
#     print(value)

# # 3. Print every key: value pair using items()
# print("\n--- Key: Values Pairs ---")
# for key, value in student.items():
#     print(f"{key}: {value}")

#-----------------------------------------------------------------------------------------------

# 11. Loop over the set {10, 20, 30} and print each item. Run it twice. Is the order guaranteed?
# my_set = {"apple", "mango", "kiwi"}
# for item in my_set:
#     print(item) #No, the order is not guaranteed because Python sets are unordered collections based on hash tables.

#? If you need a predictable order, sort first:

# for item in sorted(my_set):
#     print(item)

#-----------------------------------------------------------------------------------------------

# 12. Predict the output: what happens if you change a list while looping over it, like removing items inside for x in nums:? Try it with [1, 2, 3, 4] and removing the even numbers, and explain the result.

# num_list = [1, 2, 3, 4] 
# for x in num_list:
#     if x % 2 == 0:
#         num_list.remove(x)
#         print(x)
# print(num_list)

#------------------------------------------------------------------------------------------

#! Part 3: while loops
# 13. Print the numbers from 1 to 10 using a while loop. Why do you need to write i += 1 yourself here, and not in a for loop?

# i = 1
# while i <= 10:
#     print(i)
#     i += 1 # Manually increments i so the loop eventually stops

#We must write i += 1 manually in a while loop because while only checks a condition and does not automatically track or change variables, whereas a for loop uses an iterator that automatically fetches the next item on each pass.

# 14. Take numbers from the user one at a time until they type 0, then print the total. (Use while True with break.)
# total = 0
# while True:
#     num = int(input("Enter a number: "))
#     if(num == 0):
#         break
#     total += num
# print("Total:", total)

# 15. Keep asking for a password until the user enters the correct one. Print "Access granted" at the end.
# password = "user1234"
# attempts = 0
# max_attempt = 3
# while attempts < max_attempt:
#     attempt = input("Please enter your password: ")
#     if attempt == password:
#         print("Access granted")
#         break
#     attempts += 1
#     print(f"Wrong password ({max_attempt - attempts}) tries attempt")
# else:
#     print("Your account is locked!")


# 16. Predict the output: what does this print, and how many times does the loop run?

# n = 5
# while n > 0:
#     n -= 2
#     print(n)

# Original Q16 (decrement, then print): prints 3, 1, -1.
# The check happens at the top of each round, but n changes before the print.
# Swapped (print, then decrement): prints 5, 3, 1, so every printed value passed the check.


# 17. Count how many digits a number has using a while loop and // 10.
n = 4521
i = 0
while n > 0:
    n = n // 10
    i += 1
print(i)