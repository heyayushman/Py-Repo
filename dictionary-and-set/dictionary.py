#? Dictionary with mixed data types: A dictionary can contain values of different data types, 
#? including strings, numbers, lists, and even other dictionaries.

#-----------------------------------------------------------------------
dict = {
    "name" : "Maxine",
    "age" : 22,
    "subjects" : ["Math", "Science", "History"],
    "city" : "New York",
    "is_student" : True,
    "marks" : [90, 85, 92],
    "tuple" : ("dict", "set", "list"),
    94.2: 25.5
}

#---------------------------------------------------------------------
# #Accessing values in a dictionary: bracket notation [dict["key"]], or .get("key") the key must be in quotes
# print(f"My name is {dict["name"]} and i am {dict["age"]}")  # Output: Maxine 

# print(dict.get("age"))   # Output: 22

# dict["state"] = "United States"  # Adding a new key-value pair to the dictionary
# dict["phone"]  = "123-456-7890"  # Adding another key-value pair to the dictionary
# print(dict[94.2])  # Output: 25.5
# print(dict)

# print(dict["school"]) # This will raise a KeyError since "school" is not a key in the dictionary


# for key in dict:
#     print(f"{key} : {dict[key]}")  # Output: key-value pairs in the dictionary
#------------------------------------------------------------------------------------------------

null_dict = {}  # Creating an empty dictionary

null_dict["name"] = "Zucker"  
# print(null_dict)  

#------------------------------------------------------------------------------------------------

#Nested dictionary: A dictionary can contain another dictionary as a value, allowing for more complex data structures.
student = {
    "name" : "Jane",
    "subjects" :{
        "Math" : 90,
        "Chemistry" : 85,
        "Physics" : 92
    }
}

# print(student)
# print(student["subjects"]["Math"])  # Output: 90

#------------------------------------------------------------------------------------------------

#Dictionary Methods: Python provides several built-in methods for working with dictionaries, such as keys(), values(), items(), get(), pop(), and update().



product = {
    "product_id" : 12345,
    "product_name" : "Laptop",
    "price" : 999.99,
    "in_stock" : True,
    "specs" : {
        "processor" : "Intel i7",
        "ram" : "16GB",
        "storage" : "512GB SSD",
        "display" : "15.6 inch",
        "keyboard" : "Backlit"
    }
}

#------------------------------------------------------------------------------
#! It is important to note that the keys in a dictionary must be unique and immutable (e.g., strings, numbers, tuples), while the values can be of any data type and can be duplicated.

#! key() method: Returns a view object that displays a list of all the keys in the dictionary.

#? product.keys(): Returns all the keys of the dictionary

# print(product.keys())  # Returns all the keys of the dictionary
# print("----------------------------")

#! value() method: Returns a view object that displays a list of all the values in the dictionary.

# print(product.values())  # Returns all the values of the dictionary

#! items() method: Returns a view object that displays a list of all the key-value pairs in the dictionary.

#? print(product.items())  # Returns all the key-value pairs of the dictionary

#! items can be stored in a variable and can be accessed using indexing.
#! items can be used to iterate over the key-value pairs of the dictionary using a for loop.

pairs = list(product.items())  # Returns all the key-value pairs of the dictionary
# print(pairs[0])  # Output: ('product_id', 12345)
# print(pairs[1])  # Output: ('product_name', 'Laptop')


#-------------------------------------------------------------------------------

#! To access the value associated with a specific key in a dictionary, you can use either bracket notation [] or the get() method.

#? product.get("key"):  Returns the value associated with the key "price"

# print(product["product_name"])  # Output: Laptop
# print(product.get("product_name"))  # Output: Laptop

#! Difference between bracket notation and get() method: If the key does not exist in the dictionary, bracket notation will raise a KeyError, while the get() method will return None (or a default value if specified).

#------------------------------------------------------------------------------
#! pop() method: Removes the key-value pair with the specified key from the dictionary and returns the value associated with that key.

# product.pop("in_stock")  # Removes the key-value pair with the key "in_stock" from the dictionary
# print(product) # Output: {'product_id': 12345, 'product_name': 'Laptop', 'price': 999.99, 'specs': {'processor': 'Intel i7', 'ram': '16GB', 'storage': '512GB SSD', 'display': '15.6 inch', 'keyboard': 'Backlit'}}


#------------------------------------------------------------------------------
#! update() method: Updates the value associated with the specified key in the dictionary. If the key does not exist, it will be added to the dictionary.

# new_specs = {
#     "GPU" : "RTX 3090",
#     "OS" : "Windows 11"
# }

# product.update(new_specs) # Updates new value associated with the key "GPU" in the dictionary

#product["price"] = 1099.99  # Updates the value associated with the key "price" in the dictionary

print(product)  


#------------------------------------------------------------------------------------

#! Type casting: The keys and values of a dictionary can be converted to different data types using type casting functions such as list(), tuple(), set(), etc.


# print(list(product.keys()))  # Converts the keys of the dictionary to a list
# print(len(list(product.keys())))  # Converts the keys of the dictionary to a list. and returns the length of the list
# print(list(product.values()))  # Converts the values of the dictionary to a list 
# print(tuple(product.values()))  # Converts the values of the dictionary to a tuple 


