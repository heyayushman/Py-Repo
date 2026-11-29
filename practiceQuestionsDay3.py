#ask the user to enter names of their 3 favorite movies and store then in a list

# movie1 = input("enter movie 1: ")
# movie2 = input("enter movie 2: ")
# movie3 = input("enter movie 3: ")

# fav_movies = []
# fav_movies.append(movie1)
# fav_movies.append(movie2)
# fav_movies.append(movie3)

# print(fav_movies)

#-----------------------------------------------------------------------------------------------------------------

#check if a list contains a palindrome of elements. 

# element = [1, 2 , 3, 2, 1]

# element2 = element.copy()
# print(element2)
# element2.reverse()


# if(element == element2):
#     print("Palindrome list")
# else:
#     print("not palindrome")

#-------------------------------------------------------------------------------------------------------------------
# word_list = [1, "abc", "abc", 1]

# word_list2 = word_list.copy()
# word_list2.reverse()

# if(word_list == word_list2):
#     print("Palindrome list")
# else:
#     print("not palindrome")


#--------------------------------------------------------------------------------------------------------------------
#3. count the number of students with grade "A" in the following tuple

# grade = ("C", "D", "A", "A", "B", "B", "A")
# print(grade.count("A")) #3


#-------------------------------------------------------------------------------------------------------------------------
#Store the above values in a list and sort them from "A" to "D"
# grade2 = ["C", "D", "A", "A", "B", "B", "A"]
# grade2.sort()
# print(grade)

#-------------------------------------------------------------------------------------------------------------------------
#* Part 1: List basics

#? 1.Create a list fruits = ["apple", "banana", "mango", "orange"]. Print the whole list, its length, the first item and the last item.
# fruits = ["apple", "banana", "mango", "orange"]
# print(fruits)
# print(len(fruits)) #length
# print(fruits[0]) #the first item
# print(fruits[-1]) #the last item

#-----------------------------------------------------------------------------------------------------------------------------

#? 2.Print fruits[1:3], fruits[:2], fruits[2:], fruits[::-1] and fruits[::2].

# print(fruits[1:3]) #['banana', 'mango']
# print(fruits[:2]) #['apple', 'banana']
# print(fruits[2:]) #['mango', 'orange']
# print(fruits[::-1]) #reverse
# print(fruits[::2]) #step 2 ['apple', 'mango']

#----------------------------------------------------------------------------------------------------------------------------
#? 3. Predict the output: [1, 2] + [3, 4], [0] * 4, 3 in [1, 2, 3], "kiwi" not in fruits.

# print([1, 2] + [3, 4], [0] * 4, 3 in [1, 2, 3], "kiwi" not in fruits) #[1, 2, 3, 4] [0, 0, 0, 0] True True

#----------------------------------------------------------------------------------------------------------------------------
#? 4. Create a list that holds an int, a float, a string and a boolean. Print each item's type(). (Python lists can mix types, unlike Java arrays.)

# data_list = [73, 83.5, "hello", True ]
# print(type(data_list[0])) #<class 'int'>
# print(type(data_list[1])) #<class 'float'>
# print(type(data_list[2])) #<class 'str'>
# print(type(data_list[3])) #<class 'bool'>

#-------------------------------------------------------------------------------------------------------------------------------
#? 5. Change the second item of fruits to "grapes". Why does this work for a list but fail for a string (Lecture 2, Q5)?

# fruits[1] = "grapes" #it works because lists are mutable unlike a string which are immutable

#------------------------------------------------------------------------------------------------------------------------------
#? 6. Create marks = [78, 92, 65, 88, 71] and print the highest, lowest and sum using max(), min() and sum(). Then print the average rounded to 2 decimals.

# marks = [78, 92, 65, 88, 71]
# print(max(marks)) #92
# print(min(marks)) #65
# total = sum(marks)
# print(total) #394
# avg = round(total / len(marks), 2)
# print(avg) #78.8
#------------------------------------------------------------------------------------------------------------------------------

#* Part 2: List methods

#?7. Start with an empty list items = []. Add "pen" with append(), add "book" at index 0 with insert(), and print the list after each step.
# items = []
# print(items)
# items.append("pen")
# print(items)
# items.insert(0, "book")
# print(items)

#----------------------------------------------------------------------------------------------------------------------------

#?8. Add the items ["bag", "bottle"] to the end using extend(). Then try append(["bag", "bottle"]) instead and compare the two results.

# items = ["book", "pen"]

# items.extend(["bag", "bottle"]) #it added two values in the existing list when a list is passed 
# # print(items) #['book', 'pen', 'bag', 'bottle']
# items.append(["bag", "bottle"]) #it creates a nested list of given items, because when we pass a list, it creates a new list inside the existing list but it adds items, when only values are passed
# print(items) #['book', 'pen', 'bag', 'bottle', ['bag', 'bottle']]

# a = ["pen", "book"]
# b = ["pen", "book"]
# extra = ["bag", "bottle"]

# a.extend(extra)
# print(a) #extend() adds each element of an iterable one by one.

# b.append(extra)
# print(b) #append() adds exactly one item, whatever it is

# print(len(a)) #4
# print(len(b)) #3

#----------------------------------------------------------------------------------------------------------------------------
#?9. Remove "pen" using remove(). What happens if you try to remove an item that isn't in the list?
# items.remove("pen")
# print(items) #['book', 'bag', 'bottle', ['bag', 'bottle']]

# items.remove("doll") #ValueError: list.remove(x): x not in list

#--------------------------------------------------------------------------------------------------------------------------
# #?10. Use pop() with no argument, then pop(0). Print the value each call returns and the list afterwards.
# print(items.pop()) #removes ['bag', 'bottle'] - it removes the nested list
# print(items) #['book', 'bag', 'bottle']

# print(items.pop(0)) #removes the first item - book
# print(items) #['bag', 'bottle']

# #--------------------------------------------------------------------------------------------------------------------------
# #?11. Sort [45, 12, 89, 3, 67] in ascending order with sort(), then in descending order with sort(reverse=True).
# nums = [45, 12, 89, 3, 67]
# nums.sort()
# print(nums) #[3, 12, 45, 67, 89]

# nums.sort(reverse=True)
# print(nums) #[89, 67, 45, 12, 3]

#--------------------------------------------------------------------------------------------------------------------------
#?12. What is the difference between nums.sort() and sorted(nums)? Test both and print nums after each. What does print(nums.sort()) show?
# numbers = [89, 67, 45, 12, 3]
# print(sorted(numbers)) #[3, 12, 45, 67, 89] 
# print(numbers) #original unchanged

# numbers.sort() #[3, 12, 45, 67, 89] - sorts the list in ascending order
# print(numbers.sort()) #shows None

# print(numbers)
#both the methods are used to sort a list in ascending order
# sort() changes the original list and returns None.
# sorted() returns a new sorted list and leaves the original unchanged.

#-----------------------------------------------------------------------------------------------------------------------------
#?13. Reverse a list in two ways: with reverse() and with slicing. Which one changes the original list?
# fruit_list = ["apple", "mango", "guava", "kiwi"]

# reversed_list = fruit_list[::-1] 
# print(reversed_list) #['kiwi', 'guava', 'mango', 'apple']
# print(fruit_list) #['apple', 'mango', 'guava', 'kiwi'] - kept the original list unchanged

# fruit_list.reverse() 
# print(fruit_list) #['kiwi', 'guava', 'mango', 'apple'] - changed the original list
# reverse() method changes the original list 
#slicing does not change the original list

#-----------------------------------------------------------------------------------------------------------------------------
#?14. Use count() to count how many times 2 appears in [1, 2, 3, 2, 4, 2], and index() to find where 3 is.
# num_list = [1, 2, 3, 2, 4, 2]
# print(num_list.count(2)) #3 times 

# print(num_list.index(3)) #returns the index of element (2)
# print(num_list.index(2))  # 1, the position of the FIRST match only
# print(num_list.index(9)) # ValueError: 9 is not in list
#------------------------------------------------------------------------------------------------------------------------------

#?15. Create an empty list with clear() on a list that has items. Then use del to delete only the item at index 1 from a different list.

# num_list = [1, 2, 3, 2, 4, 2]

# num_list.clear() #[] 
# print(num_list) #empty a list that has items using clear()

# fruit_list = ["apple", "mango", "guava", "kiwi"]

# print(fruit_list) #['apple', 'mango', 'guava', 'kiwi']

# del fruit_list[1]

# print(fruit_list) #['apple', 'guava', 'kiwi']


#! Part 3: Tuples -------------------------------------------------------------------------------------------------------

#16. Create a tuple colors = ("red", "green", "blue"). Print its length, the first item and a slice of the last two items.
# color = ("red", "green", "blue")
# print(len(color)) # length is 3
# print(color[0]) # red
# print(color[1:]) #('green', 'blue')

#------------------------------------------------------------------------------------------------------------------------

#17. Try colors[0] = "yellow". What error do you get, and why?
# color2 = ("red", "pink", "green")
# color[0] = "yellow" #TypeError: 'tuple' is not mutable like lists
#----------------------------------------------------------------------------------------------------------------------

#18. Create a tuple with one item. What is the type of (5) and what is the type of (5,)? Print both with type().
# num = (5)
# print(type(num)) # the type is int because, tuple does not consider it as a tuple, instead it considers as single value
# num = (5,)
# print(type(num)) #the type is now a tuple with a comma at last
#----------------------------------------------------------------------------------------------------------------------

#19. Unpack point = (10, 20, 30) into three variables x, y, z and print them. Then swap two variables using a tuple, like on Day 1.
# x, y , z = 10, 20, 30

# print(f"x: {x}, y: {y}, z: {z}") #unpacked points

# y, x = 10, 20
# print(f"x: {x} and y: {y}") #two variable swapped using a tuple

#----------------------------------------------------------------------------------------------------------------------

#20. Convert a tuple to a list, add an item, and convert it back to a tuple. This is how you "change" a tuple.
# my_tuple = (1, 2, 3)
# my_list = list(my_tuple) #converted to a list
# print(my_list) 

# my_list.append(5) #added an item
# print(my_list)

# new_tuple = tuple(my_list) #converted back to a tuple
# print(new_tuple) 
#----------------------------------------------------------------------------------------------------------------------

#21. Use count() and index() on the tuple (1, 2, 3, 2, 2). Which list methods does a tuple not have, and why?

# tup = (1, 2, 3, 2, 2)
# print(tup.count(2)) # returns the numbers of element

# print(tup.index(2)) #returns index of first occurrence


# Category	        Missing List Methods	        Why Tuples Don't Have Them
#------------------------------------------------------------------------------------------------------------------------
# Adding items	    append(), insert(), extend()	A tuple's size is locked once created.
# Removing items	remove(), pop(), clear()	    Elements cannot be deleted from a tuple.
# Reordering	    sort(), reverse()	            Changing item positions modifies the tuple in place.
# Copying	        copy()	                        Unnecessary, since an unchangeable object doesn't need a safe duplicate to protect against accidental edits.

#! Part 4: Predict the output---------------------------------------------------------------------------------

#22. Predict, then run:

# a = [1, 2, 3]
# b = a
# b.append(4)
# print(a)
#Why does a change? Now repeat with b = a.copy() and compare.
# b = a doesn't copy the list, it gives the same list a second name.
# So b.append(4) changes the list that a also points to.


# a = [3, 4, 5]
# b = a.copy()
# b.append(6)
# print(a)

# .copy() creates a separate list, so changes to b don't affect a.'
#'a' does not change because 'b' is the copy of the original list, the changes made in copied list does not affect the original list

#23. Predict, then run:

# nums = [10, 20, 30, 40, 50]
# print(nums[-1], nums[-2:], nums[1:-1], nums[10:]) #50 [40, 50] [20, 30] []


#24. Predict, then run: print([1, 2, 3] == [1, 2, 3]) and print([1, 2, 3] is [1, 2, 3]). Explain why the answers differ.
# print([1, 2, 3] == [1, 2, 3]) #(==) is used for Equality check, since both lists contains same elements in the same order, so their values are equal (True) 
# print([1, 2, 3] is [1, 2, 3]) #Python creates two different locations for different list objects, since both are different objects, 'is' returns False (it is used for checking the identity)


#25. Predict, then run:

# t = ([1, 2], 3)
# t[0].append(99)
# print(t)

#? Why does it work if tuples are immutable? 
# A tuple stores references to objects, and immutability means you can't change which objects it holds. 
# The first item is a list, and the list itself is mutable, so changing the list is allowed. 
# What you can't do is replace the item:
"""t[0] = [5, 6]    # TypeError"""


#! Part 5: Mini programs---------------------------------------------------------------------------
#26. Second largest: given a list of numbers, print the second largest value without using a loop. (Hint: sort it, or use sorted() and an index. Think about duplicates like [5, 5, 3].)
given_nums = [3, 6, 2, 5, 2, 3, 5, 4, 7]

given_nums.sort()

largest = given_nums[-1]

first_largest_index = given_nums.index(largest)

if first_largest_index == 0:
    print("No second largest number exists (all elements are duplicate).")
else:
    second_largest = given_nums[first_largest_index - 1]
    print(f"Second largest: {second_largest}")

#27. Remove duplicates: take [1, 2, 2, 3, 3, 3, 4] and print a list with each value once. Try list(set(...)), and notice what happens to the order. (Sets come in Lecture 4, so treat it as a preview.)
dup_values = [1, 2, 2, 3, 3, 3, 4]
print(list(set(dup_values))) #For small integers a set often looks sorted, but Python doesn't guarantee any order. 

words = ["pen", "book", "pen", "bag", "book"]
print(list(set(words)))    # order can change between runs

#28. Swap ends: swap the first and last items of a list using tuple-style swapping, with no temp variable.
nums = [1, 2, 3, 4, 5]

nums[0], nums[-1] = nums[-1], nums[0]
print(nums)

#29. Check sorted: print True if a list is already sorted in ascending order, and False otherwise, by comparing it with sorted(list).
my_list = [5, 8, 2, 4, 3]

print(my_list == sorted(my_list))
# if my_list == sorted(my_list):
#     print("True")
# else:
#     print("False")

#30. Shopping list: start with cart = ["milk", "eggs"]. Take an item from the user. If it is already in the cart, print "Already in cart", otherwise add it and print the cart and its total count.

my_cart = ["milk", "eggs"]
user_input = input("Enter item: ")

if user_input in my_cart:
    print("Already in cart")
else:
    my_cart.append(user_input)
    print(my_cart)
    print(f"Total items: {len(my_cart)}")