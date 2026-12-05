# Part 1: Dictionary basics

#1. Create student = {"name": "Ravi", "age": 20, "course": "BCA"}. Print the whole dictionary, its length, and the value for the key "name".
# student = {"name": "Ravi", "age": 20, "course": "BCA"}
# print(student)
# print(len(student))
# print(student.get("name"))  # Output: Ravi

#2. Access student["age"] and student.get("age"). Then try both with a missing key like "city". What does each one do?
# print(student["age"])  # Output: 20
# print(student.get("age"))  # Output: 20
# print(student["city"]) #it raises KeyError
# print(student.get("city")) #does not raise any error, it returns None

#3. Add a new key "city" with the value "Bengaluru", and change "age" to 21. Print the dictionary after each step.
# student["city"] = "Bengaluru"
# print(student)
# student["age"] = 21
# print(student)

#4. Predict the output: "name" in student, "Ravi" in student, "city" not in student. Why is the second one different from what you might expect?
# print("name" in student)          # True: "name" is a key
# print("Ravi" in student)          # False: in checks keys, not values
# print("city" not in student)      # False: "city" was added in Q3, so it is a key

#5. Create a dictionary using dict(a=1, b=2, c=3). How is it different from the curly-brace form?
a = dict(a=1, b=2, c=3)
b = {"a": 1, "b": 2, "c": 3}

# print(a)         # {'a': 1, 'b': 2, 'c': 3}
# print(b)         # {'a': 1, 'b': 2, 'c': 3}
# print(a == b)    # True

#6. What happens if you write the same key twice, like {"a": 1, "a": 2}? Predict and then run it.
# my_dict = {"a": 1, "a": 2} #it does not allow duplicate name
# print(my_dict)

#7. Can a list be a dictionary key? What about a tuple? Try both and note the error. (Hint: keys must be immutable.)
# A list cannot be a dictionary key, because keys must be immutable (hashable).
# bad = {[1, 2, 3]: "x"}    # TypeError: unhashable type: 'list'

# A tuple can be a key, because it is immutable.
# good = {(1, 2, 3): "x"}
# print(good)                  # {(1, 2, 3): 'x'}

# bad2 = {([1], 2): "x"}    # TypeError: unhashable type: 'list'

#----------------------------------------------------------------------------------------------------------------

#! Part 2: Dictionary methods

#8. Print student.keys(), student.values() and student.items(). Convert each one to a list with list().
# user = {"name": "Maxine", "age": 20, "address": "US"}

# print(user.keys())
# print(list(user.keys()))
# print(user.values())
# print(list(user.values()))
# print(user.items())
# print(list(user.items()))

#9. Use update() to add {"grade": "A", "age": 22} to student. What happens to the key that already exists?
# my_student = {"name": "Sam", "roll":13, "age": 19, "course" : "Arts"}
# print(my_student)
# more_info = {
#     "grade":"A",
#     "age": 22
# }
# # update() overwrites the value of keys that already exist and adds the new ones.
# my_student.update(more_info)
# print(my_student)


#10. Remove "course" using pop(). Print the value it returns and the dictionary afterwards. What happens if you pop() a key that doesn't exist?
# my_student = {"name": "Sam", "roll":13, "age": 19, "course" : "Arts"}
# print(my_student.pop("course")) #Arts
# print(my_student)
# print(my_student.pop("Leg", "not found")) #KeyError


#11. Remove the last inserted item with popitem(). What does it return?
# objects = {"bird": "parrot", "animal": "cat", "food": "cake", "device": "laptop"}
# objects["student"] = "girl"
# print(objects)
# print(objects.popitem())
# print(objects)

# popitem() removes the last inserted pair and returns it as a (key, value) tuple.


#12. Delete the key "city" using del, then empty the whole dictionary using clear().
# student = {"name": "Ravi", "age": 20, "course": "BCA"}
# student["city"] = "Bengaluru"
# print(student)
# del(student["city"])
# print(student)
# student.clear();
# print(student) #{}

# #? 13. Use setdefault("country", "India") on a dictionary. Run it twice and compare. How is it different from d["country"] = "India"?
# student = {"name": "Ravi", "country":"Nepal"}
# print(student.setdefault("country", "India"))
# print(student.setdefault("country", "US"))
# print(student)
# student["country"] = "India"
# print(student)

#? setdefault() adds the key only if it is missing, and returns the value stored for that key.
#? d[key] = value always overwrites the existing value.

#? 14. Use get("phone", "Not available") on a dictionary with no phone key. Why is the second argument useful?
store = {
    "Brand" : "Nokia",
    "Model": 300,
    "Color" : "Black",
    "Price" : 23500,
}

# get(key, default) returns the default instead of None (or a KeyError with []) when the key is missing.
# If the key exists, the default is ignored.

# print(store.get("phone"))                    # None
# print(store.get("phone", "Not available"))   # Not available
# print(store.get("discount", 0))              # 0, so Price - discount still works

#------------------------------------------------------------------------------------------------------------------------------------------------------------------

#? 15. Make a copy of a dictionary with copy(). Change the copy and check that the original didn't change.
my_obj = {
    "name" : "Maxine",
    "age" : 29,
    "address" : "Hawkins",
    "beautiful" : True,
}

# print(my_obj)
copied_obj = my_obj.copy()

copied_obj["age"] = 30
copied_obj["city"] = "Indiana"
# print(copied_obj)
#changes made to the copied dictionary does not change the original.
# print(my_obj)

alias = my_obj      # not a copy
alias["age"] = 99
# print(my_obj)       # {'name': 'Maxine', 'age': 99, 'address': 'Hawkins'}  (changed!)

# copy() makes a separate dictionary, so changing the copy leaves the original alone.
# Plain assignment (b = a) only adds a second name for the same dictionary.


#! Part 3: Nested dictionaries----------------------------------------------------------------------------------------------------------------------

#16. Create a nested dictionary

students = {
    "s1": {"name": "Asha", "marks": 85},
    "s2": {"name": "Ravi", "marks": 72}
}

#Print Ravi's marks using two keys in a row.
# print(students["s2"]["marks"])

# first key picks the student, second key picks the field.
# print(students.get("s9", {}).get("marks", "No record"))    # No record

#17. Add a third student "s3" to students, and change Asha's marks to 90.
students["s3"] = {"name" : "Rahul", "marks" : 87}
# print(students)
# students["s1"]["marks"] = 90
# print(students)


#18. Create a dictionary whose values are lists, like {"fruits": ["apple", "mango"], "veggies": ["carrot"]}. Add "banana" to the fruits list, and print the number of fruits.

items = {"fruits": ["apple", "mango"], "veggies": ["carrot"]}
# items["fruits"].append("banana")
# print(items)
# print(len(items["fruits"])) #3

# items["fruits"] is the list, so append() and len() work on it directly.
# len(items) would count the keys (2), not the fruits.


#! Part 4: Sets ----------------------------------------------------------------------------------------------------------------------------------------------
#19. Create nums = {1, 2, 3, 3, 2, 1}. Print it and its length. What happened to the duplicates?
# nums = {1, 2, 3, 3, 2, 1}
# print(nums)
# print(len(nums)) #3 because sets do not allow duplicate values
# A set keeps one copy of each value; duplicates are silently dropped (no error).


#20. How do you create an empty set? Print type({}) and type(set()). Predict first, because this catches many people out.
# empty_set = set()
# print(type(empty_set))
# my_set = {}
# print(type(my_set))

# {} creates an empty dictionary, not an empty set. Use set() for an empty set.
# Curly braces make a set only when they hold items without key: value pairs, like {1, 2}.

#21. Add 10 with add() and several items with update([20, 30]). Print the set after each step.
# empty_set = set()
# empty_set.add(10)
# print(empty_set)

# obj = [20, 30, 40]
# empty_set.update(obj)
# print(empty_set)
# # add() adds exactly one item; update() adds every item from a list, tuple, set or string.
# # empty_set.add([20, 30]) fails with TypeError: unhashable type: 'list'

# s = {10, 20}
# s.add(10) # no error, and the set doesn't change: {10, 20}
# print(s)

# s.update("hi")    # a string is iterated letter by letter
# print(s)          # adds 'h' and 'i' as two separate items

#22. Remove an item with remove() and another with discard(). Then try both on an item that isn't in the set. What is the difference?
# s = {1, 2, 3, 4, 5}

# s.remove(4)         # exists: removed
# print(s)            # {1, 2, 3, 5}

# s.discard(5)        # exists: removed
# print(s)            # {1, 2, 3}

# s.discard(9)        # missing: nothing happens, no error
# print(s)            # {1, 2, 3}

# s.remove(9)       # KeyError: 9

# remove() raises a KeyError if the item is missing; discard() silently does nothing.   

#? 23. Try nums[0] on a set. What error do you get, and why? (Hint: sets have no order.)
nums = {1, 2, 3, 4, 5}
# print(nums[0]) #TypeError, because set does not have any order, there is no indexing technique
# print(sorted(nums)[0])      # 1, the smallest item: sorted() returns a list
# print(list(nums)[0])        # works, but which item you get is arbitrary


#24. Predict, then run: {1, 2, 3} == {3, 2, 1}, and {1, 2} == [1, 2].
# print({1, 2, 3} == {3, 2, 1})   # True: sets ignore order, so they are equal if they hold the same items
# print({1, 2} == [1, 2])         # False: a set and a list are different types, so they are never equal

#! Part 5: Set operations -------------------------------------------------------------------------------------------------------------------------------
#25. With a = {1, 2, 3, 4} and b = {3, 4, 5, 6}, print the union (|), intersection (&), difference (a - b, then b - a) and symmetric difference (^). Then do the same using the methods union(), intersection(), difference() and symmetric_difference().
# a = {1, 2, 3, 4}
# b = {3, 4, 5, 6}

# print(a|b) #{1, 2, 3, 4, 5, 6}
# print(a&b) #{3, 4}
# print(a - b) #{1, 2}
# print(b - a) #{5, 6}
# print(a ^ b) #{1, 2, 5, 6}

# print(a.union(b))#{1, 2, 3, 4, 5, 6}
# print(a.intersection(b))#{3, 4}
# print(a.difference(b)) #{1, 2}
# print(b.difference(a)) #{5, 6}
# print(a.symmetric_difference(b)) #{1, 2, 5, 6}

#26. Check with issubset() and issuperset() whether {1, 2} is a subset of a, and whether a is a superset of {1, 2}.
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# print({1, 2}.issubset(a)) #True
# print(a.issuperset({1, 2})) #True
# # {1, 2}.issubset(a) and a.issuperset({1, 2}) describe the same fact from opposite sides.

#27. Use isdisjoint() to check whether {1, 2} and {8, 9} have nothing in common.
# print({1, 2}.isdisjoint({8, 9}))    # True: no common items
# print({1, 2}.isdisjoint({2, 3}))    # False: they share 2

#* isdisjoint() is True when the two sets have no items in common (their intersection is empty).


#! Part 6: Mini programs ------------------------------------------------------------------------------------------------------------------
#? 28. Word frequency (no loops): given the list ["apple", "mango", "apple", "kiwi", "mango", "apple"], use set() and count() to print how many times "apple" appears, and how many different words there are. (Full counting needs loops, which come in Lecture 5.)

words = ["apple", "mango", "apple", "kiwi", "mango", "apple"]

# print(words.count("apple")) #3

# unique_word = set(words) 
# print(unique_word) #{'kiwi', 'apple', 'mango'}
# print(len(unique_word)) #3
# print(words.count("banana"))

# Needs a loop (Lecture 5):
# for w in set(words):
#     print(w, words.count(w))

#? 29. Common friends: two friends' contacts are {"Asha", "Ravi", "Meena", "Kiran"} and {"Ravi", "Kiran", "Tara"}. Print the contacts they have in common, the contacts only the first person has, and everyone combined.
# friend1 = {"Asha", "Ravi", "Meena", "Kiran"}
# friend2 = {"Ravi", "Kiran", "Tara"}

# print(friend1.intersection(friend2)) #{'Ravi', 'Kiran'}
# print(friend1.difference(friend2)) #{'Meena', 'Asha'}
# print(friend1.union(friend2)) # everyone: {'Asha', 'Ravi', 'Meena', 'Kiran', 'Tara'}


#? 30. Simple phone book: start with phone_book = {"Asha": "9876543210", "Ravi": "9123456780"}. Take a name from the user. If it's in the dictionary, print the number, otherwise print "Contact not found". Then take a number from the user and add the contact if it wasn't found.

phone_book = {"Asha": "9876543210", "Ravi": "9123456780"}

user_name = input("Enter a name to search: ").strip().title()

if(not user_name):
    print("Please enter a name ")
elif(user_name in phone_book):
    print(f"{user_name}: {phone_book[user_name]}")
else:
    print("Contact not found !")
    number = input("Enter number to save ").strip()
    if(number.isdigit() and len(number) == 10):
        phone_book[user_name] = number
        print("Contact Saved")
        print(phone_book)
    else:
        print("Invalid number: enter exactly 10 digits")
    