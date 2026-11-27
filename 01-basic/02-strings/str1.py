# str1 = "this code is written in python "
# str1 = "this code is written\r in python"
# str1 = "this code is written\b in python"
# str2 = 'welcome to python programming'
# str3 = """This is a string, 
# created in python"""


# final_str = str1 + str2
# print(final_str)

#?length of string

# str = "Hello World"
# print(len(str))

#indexing: accessing characters using indexes

# print(str[0])
# print(str[1])
# print(str[2])

# #slicing - accessing parts of string
# print(str[0:8])
# print(str[:4]) #is same as str[0:4]
# print(str[1:]) #is same as str[1:len(str)]

#slicing - negative

# str1 = "Apple"
# print(str1[-3:-1]) #pl
# print(str1[-5:-1]) #Appl

#String Function

str = "i am learning python."

# print(str.endswith("er.")) #returns True, if string ends with substr
# # str = str.capitalize()
# print(str.capitalize()) #capitalizes 1st character, does not change the original string
# print(str)

# print(str.replace("a", "o")) #replaces all occurrences of old with new, here "a" is being replaced with "o"
# print(str.replace("python", "JavaScript")) #replaces all occurrences of old with new, here "python" is being replaced with "Java"

# print(str.find("am")) #returns 1st index of 1st occurrence, here "am" is at 02nd index
# print(str.find("k")) #returns -1 if the word does not exist in the string

# print(str.count("a")) #counts the occurrence of substr in str

#? Practice questions

#Take input user's first name and print it's length

# user_name = input("Enter user name: ")
# print(f"Length of user's name: {len(user_name)}")

# write a program to find the occurrence of "$" in a String.

str_count = "Hello many $ dollars do you have, i have $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ this many dollars"

print(f"Number of \"$\" is {str_count.count("$")}")
