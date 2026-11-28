#? Tuple: A built-in data types that let us create immutable sequence of values.

# list = [64, 58, 25, 98, 44, 32] #this is list enclosed with []

# tup = (62, 57, 91, 73, 28, 33) #this is tuple whose values are enclosed with parentheses

# print(tup)
# print(type(tup)) #<class 'tuple'>

# print(tup[0]) #can be accessed with index

# tup[0] = 85 #it is not allowed

#--------------------------------------------------------------------------------------------------------------------------
#? We can create an empty tuple
# tup1 = ()
# print(tup1)
# print(type(tup1))

# tup1 = (2, 5)
# print(tup1)

#---------------------------------------------------------------------------------------------------------------------------

#? When a tuple contains a single value it must be written with a comma, otherwise python will consider it as a number
# tup2 = (1,) # <class 'tuple'>

# tup2 = (1) # <class 'int'>
# tup2 = (1.0) # <class 'float'>
# tup2 = ("hello") # <class 'str'>

# print(type(tup2))

#*****************************************************************************************************************************

#Slicing in tuple

# tup3 = (1, 2, 3, 4, 5, 6, 7)

# print(tup3)

# print(tup3[:4]) #same as [0:4] (starting from 0 till 4th index (4th index is not included))
# print(tup3[1:]) #same as [1:len(tup)] - (2, 3, 4, 5, 6, 7)

# print(tup3[-3:-1]) #(5, 6)

#******************************************************************************************************************************

#Tuple Methods

tup4 = (2, 1, 3, 1)

#index(el) - returns index of first occurrence

print(tup4.index(1)) #index 1

#count(el) - counts total occurrence
print(tup4.count(1)) #2