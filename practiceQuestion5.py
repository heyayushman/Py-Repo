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
# n = 4521
# i = 0
# while n > 0:
#     n = n // 10
#     i += 1
# print(i)


#------------------------------------------------------------------------------------------

#! Part 4: break, continue, pass and loop else
# 18. Print the numbers from 1 to 20, but skip every multiple of 3 using continue.
# for i in range(1, 21):
#     if i % 3 == 0:
#         continue
#     print(i)

# 19. Loop through [4, 8, 15, 16, 23, 42] and stop as soon as you find a number greater than 20, printing it. Use break.
# my_list = [4, 8, 15, 16, 23, 42]
# for num in my_list:
#     if num > 20:
#         print(num)
#         break

# 20. Write a loop that checks whether a number is prime, using for ... else. Test it on 2, 9, 17 and 1.
# num = 0
# if num <= 1:
#     print(num,"is not a prime number")
# else:
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             print(num, "is not a prime number")
#             break
#     else:
#         print(num, "is a prime number")

# 21. What does pass do? Write a loop with an if that uses pass for numbers you don't want to handle yet, and explain how it differs from continue.
# pass is a null statement that does nothing. It is used as a placeholder for future code.

# num = 5
# for i in range(1, 11): 
#     if i % 2 == 0:
#         # pass
#         print(i) #(pass does nothing, so print still runs)
# for i in range(1, 11): 
#     if i % 2 == 0:
#         continue
#     print(i) 

# pass does nothing: it only fills a block that can't be empty, and the lines below it still run.
# continue skips the rest of the current round.

# 22. Predict the output: which of these prints "done"? Why?
# for i in range(3):
#     print(i)
# else:
#     print("done") 

# for i in range(3):
#     if i == 1:
#         break
# else:
#     print("done") 

# for-else: the else block runs only if the loop ended without a break.
# 1st loop: no break, so it prints done.
# 2nd loop: break at i == 1, so else is skipped and nothing prints.


#------------------------------------------------------------------------------------------------------------

#! Part 5: Nested loops and patterns
# 23. Print this pattern for n = 5
# *
# **
# ***
# ****
# *****

# n = 5
# for i in range(1, n + 1):
#     for j in range(i):
#         print("*", end="")
#     print()

# Outer loop = rows, inner loop = stars in that row.
# end="" keeps stars on one line; a bare print() ends the row.

# 24. Print the same pattern reversed (5 stars down to 1).

# *****
# ****
# ***
# **
# *
# n = 5
# for i in range(n, 0, -1): #alternatively (1, n + 1)
#     for j in range(i): #alternatively ( n - i + 1)
#         print("*", end="")
#     print()

# 25. Print a number triangle for n = 4:
# 1
# 1 2
# 1 2 3
# 1 2 3 4

# n = 10
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()
# Outer loop = row number i; inner loop prints 1..i on one line; bare print() ends the row.

# 26. Print the multiplication tables from 1 to 5 using a nested loop, one table after another.

# num = 5
# for i in range(1, num + 1):
#     for j in range(1, 11):
#         print(i, " * ", j, " = ", i * j)
#     print("------------------------------")

# Outer loop picks the table (i), inner loop goes through the rows 1-10 (j).
# Both loop variables must appear in the print, or the table never changes.


#----------------------------------------------------------------------------------------
#! Part 6: Mini programs
# 27. Sum of digits: take any number and print the sum of its digits using a loop. This is the version of Lecture 1's two-digit exercise that works for any size.
# num = 123
# total = 0
# while num > 0:
#     digit = num % 10
#     total += digit
#     num = num // 10

# print("Sum of digits:", total)


# 28. Factorial: take a number and print its factorial using a loop (no math.factorial). What should 0! give?
# num = int(input("Enter a number: "))
# fact = 1
# for i in range(1, num + 1):
#     fact *= i

# print(fact)

#Mathematically: 0! = 1

# 29. Word frequency, full version: for ["apple", "mango", "apple", "kiwi", "mango", "apple"], print every word with its count. Do it two ways: with set() and count(), and with a dictionary that you build by hand using get().

# fruits = ["apple", "mango", "apple", "kiwi", "mango", "apple"]

# # for fruit in set(fruits):
# #     print(fruit, fruits.count(fruit))

# #a dictionary by get()
# counts = {}
# for fruit in fruits:
#     counts[fruit] = counts.get(fruit, 0) + 1

# for fruit, count in counts.items():
#     print(fruit, count)





#extra question on method two
# fruits = ["banana", "apple", "banana", "orange", "apple", "banana"]

# frequency = {}

# for word in fruits:
#     frequency[word] = frequency.get(word, 0) + 1

# print(frequency)

# for word, count in frequency.items():
#     print(f"{word}: {count}")

# numbers = [10, 20, 10, 30, 20, 10, 40, 30]

# counts = {}
# for num in numbers:
#     counts[num] = counts.get(num, 0) + 1

# for n, count in counts.items():
#     print(f"{n}: {count}")

#! Why do we use set() in Method 1 but don't need it in Method 2?

#? Because:
#? - Method 1: We iterate over the original list's unique elements using set(). Without it, the same word would be counted and printed multiple times.
#? - Method 2: The dictionary automatically maintains one entry per unique key. When the same word appears again, its existing value gets updated instead of creating another entry.
#? That's the key difference.

# 30. Palindrome and reverse without slicing: take a string and reverse it using a loop (no [::-1]), then print whether it's a palindrome.

strWord = input("Enter a string: ")
reverse = ""
for letter in range(len(strWord) - 1, -1, -1):
    reverse += strWord[letter]

if strWord.lower() == reverse.lower():
    print("Palindrome")
else:
    print("Not a palindrome")

print("Reversed Word: ", reverse)