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

#13. Use setdefault("country", "India") on a dictionary. Run it twice and compare. How is it different from d["country"] = "India"?



#14. Use get("phone", "Not available") on a dictionary with no phone key. Why is the second argument useful?
#15. Make a copy of a dictionary with copy(). Change the copy and check that the original didn't change.