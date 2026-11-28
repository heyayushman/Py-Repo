#? List: same as Array in other programming languages
#List is a built-in data type that stores a set of values
#it can store different types such as integer, float, string etc

#  It can store integer/float values
marks = [85, 95.4, 67.8, 80.5, 76.2] # marks[0], marks[1] 
marks[0] = 90 #allowed in python
# print(marks)
# print(type(marks))

#--------------------------------------------------------------------------------------------------------------------------------

#It can store multiple data types in one variable
student = ["Dheeraj", 25, "Delhi"]

student[0] = "Kuldeep" # lists are mutable

# print(len(student))
# print(student[3]) #IndexError - Accessing an index which is not exist in the list

#---------------------------------------------------------------------------------------------------------------------------------

#List Slicing: Accessing parts of a list

# print(marks[1:4]) #[95.4, 67.8, 80.5]
# print(marks[:4]) #[90, 95.4, 67.8, 80.5] and marks[:4] is same as marks[0:4]
# print(marks[1:]) #[95.4, 67.8, 80.5, 76.2] and it is same as marks[1:len(marks)]
# print(marks[-3:-1]) #[67.8, 80.5]

#--------------------------------------------------------------------------------------------------------------------------------

#List Methods

numbers = [3, 5, 2]

#append() ---------------------------------------------------------------
numbers.append(8) #adds one element at the end
# print(numbers) #[3, 5, 2, 8]

#sort() -----------------------------------------------------------------
numbers.sort() #sorts in ascending order
# print(numbers) #[2, 3, 5, 8]

#sort(reverse = True) --------------------------------------------------
numbers.sort(reverse=True) #sort a list in descending order
# print(numbers) #[8, 5, 3, 2]

#reverse() --------------------------------------------------------------
numbers.reverse() #reverse the original list
# print(numbers) #[2, 3, 5, 8]

#insert(index, element) -------------------------------------------------
numbers.insert(2, 12) #insert element at specified index
# print(numbers) #[2, 3, 12, 5, 8]

#---------------------------------------------------------------------------------------------------------------------------

#remove(element) : Removes the first occurrence of the element

list = [2, 3, 4, 3, 5]
list.remove(3)
# print(list)

#---------------------------------------------------------------------------------------------------------------------------

list2 = [1, 2, 3, 4, 5]
#pop(index) : Removes the element at specified index
list2.pop(2) #specify the index inside parentheses 
# print(list2)

#---------------------------------------------------------------------------------------------------------------------------