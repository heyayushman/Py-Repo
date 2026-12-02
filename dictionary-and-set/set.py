#? set: It is a collection of unique elements. It is unordered, mutable, and does not allow duplicate values.

#? The elements of a set cannot be changed once they are added, but you can add or remove elements from a set.

#? Sets are defined using curly braces {} or the set() constructor.

#? A set is a collection which is unordered, unchangeable*, and un-indexed.

#! Note: Set items are unchangeable, but you can remove items and add new items.

#-----------------------------------------------------------------------------------


# num = {1, 2, 3, 4, 5}  # Creating a set of numbers

# set2 = {0, 1, 2, 2, 2, 2, 5, True, False}  # Creating a set with duplicate values 

# print(set2)  # Output: {1, 2, 5} - Duplicate values are removed

#! Note: The values True and 1 and False and 0 are considered the same value in sets, and are treated as duplicates

# print(num)  # Output: {1, 2, 3, 4, 5}
# print(type(num))  # Output: <class 'set'>

#----------------------------------------------------------------------------------

#? Creating a set with different data types
collection = {1, 2, 2, "apple", "banana", "cherry", 30.5, True, False, "kiwi"}  
# print(collection)  # Output: {False, True, 10, 20, 30.5, 'banana', 'cherry', 'apple'}

# print(len(collection)) # Output: 8 - The length of the set is 8, as duplicate values are removed

#----------------------------------------------------------------------------------
#! empty set:
#empty set cannot be created using empty curly braces {} as it will create an empty dictionary instead.

# empty_set = {}  # This creates an empty dictionary, not a set
# print(type(empty_set))  # Output: <class 'dict'>

empty_set = set()  # Creating an empty set using the set() constructor
# print(type(empty_set))  # Output: <class 'set'>

#----------------------------------------------------------------------------------
#! Set Methods

#? set.add(el): It adds an element

empty_set.add("Guava")
empty_set.add("Pearl")
empty_set.add(66)
empty_set.add(3.14)
empty_set.add('Mango')
empty_set.add(('apple', 'banana'))

# empty_set.add(['apple', 'banana']) # This will raise a TypeError since lists are mutable and cannot be added to a set.
# TypeError: unhashable type: 'list'

#? unhashable type: 'list' means that the list is mutable and cannot be used as an element in a set, which requires its elements to be immutable (hashable).
#? The immutable types in Python are int, float, string, tuple, and frozenset. These types can be used as elements in a set.
#? A hash value can be created for immutable types, but not for mutable types like lists and dictionaries.

#-----------------------------------------------------------------------------------

#? set.remove(el): It removes an element. If the element is not present, it raises a KeyError.
empty_set.remove("Guava")  # Removes "Guava" from the set


#-----------------------------------------------------------------------------------

#? set.discard(el): It removes an element. If the element is not present, it does not raise an error.
empty_set.discard("Pearl")  # Removes "Pearl" from the set

#-----------------------------------------------------------------------------------

#? set.clear()  # Removes all elements from the set
# empty_set.clear()  # Removes all elements from the set


#?set.pop(): It removes and returns an arbitrary element from the set. If the set is empty, it raises a KeyError.


collection_set = {"hello", "world", 4, 5, "python", "java", "c++"}
popped_element = collection_set.pop()  # Removes and returns an arbitrary element from the set

# print(popped_element)  # Output: An arbitrary element from the set

# print(collection_set)

#-----------------------------------------------------------------------------------

#set.union(set1, set2, ...): It returns a new set that contains all unique elements from the given sets.
set1 = {1, 2, 3}
set2 = {3, 4, 5}
set3 = {5, 6, 7}

union_set = set1.union(set2, set3)  # Returns a new set with all unique elements from set1 and set2 and set3

# print(union_set)  # Output: {1, 2, 3, 4, 5, 6, 7} - All unique elements from set1, set2, and set3

#-----------------------------------------------------------------------------------

#set.intersection(set1, set2, ...): It returns a new set that contains only the elements that are common to all the given sets.
setA = {1, 2, 3, 4}
setB = {3, 4, 5, 6}

intersection_set = setA.intersection(setB)  # Returns a new set with elements common to setA and setB

# print(intersection_set)  # Output: {3, 4} - Elements common to setA and setB


#-----------------------------------------------------------------------------------
#Practice Questions:
#Store following word meaning in a python dictionary and print the meaning of each word:
#table : "a piece of furniture"
#cat : "a small domesticated carnivorous mammal"

word_meaning = {
    "table" : ("a piece of furniture", "list of facts & figures"),
    "cat" : "a small domesticated carnivorous mammal"
}

# print("Meaning of table:", word_meaning["table"])  # Output: Meaning of table: a piece of furniture
# print("Meaning of cat:", word_meaning["cat"])  # Output: Meaning of cat

# print(word_meaning)  # Output: {'table': ('a piece of furniture', 'list of facts & figures'), 'cat': 'a small domesticated carnivorous mammal'}

#-----------------------------------------------------------------------------------
#You are given a list of subjects for students. Assume one classroom is required for 1 subject. How many classrooms are needed by all students.

my_subjects = {"python", "java", "C++", "python", "javascript",
"java", "python", "java", "C++", "C"}

print("Number of classrooms needed:", len(my_subjects))  # Output: Number of classrooms needed: 6 - Unique subjects are counted

#-----------------------------------------------------------------------------------
#WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with an empty dictionary & add one by one. Use subject name as key & marks as value.
# sub1 = input("Enter the name of subject 1: ")
# marks1 = int(input("Enter the marks for subject 1: "))
# sub2 = input("Enter the name of subject 2: ")
# marks2 = int(input("Enter the marks for subject 2: "))
# sub3 = input("Enter the name of subject 3: ")
# marks3 = int(input("Enter the marks for subject 3: "))

marks_dict = {}

# marks_dict[sub1] = marks1
# marks_dict[sub2] = marks2
# marks_dict[sub3] = marks3



# print("Marks Dictionary:", marks_dict)  # Output: Marks Dictionary: {'subject1': marks1, 'subject2': marks2, 'subject3': marks3}

#-----------------------------------------------------------------------------------

#Figure out a way to store 9 & 9.0 as separate values in the set. (You can take help of built-in data types)

two_values_set = {(9, 9.0)}  # This will store both 9 (int) and 9.0 (float) as separate values in the set
print("Set with 9 and 9.0:", two_values_set)  # Output: Set with 9 and 9.0: {(9, 9.0)} - Both values are stored as a tuple in the set