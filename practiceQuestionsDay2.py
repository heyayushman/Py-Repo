# Part 1: Strings basics
#?1. Create a string s = "Python Programming" and print its length using len().
s = "Python Programming"

# print(len(s)) #18

#?2. Print the first character, the last character, and the character at index -3.
# print(s[0]) #P
# print(s[-1]) #g
# print(s[-3]) #i

#?3. Slice s to print: "Python", "Programming", every second character, and the string reversed (s[::-1]).
# print(f"{s[:6]}, {s[7:]}, {s[::2]}, {s[::-1]}")

#?4. Predict the output: "Hi" * 3, "Hi" + " " + "there", "a" in "banana", "z" not in "banana".
# print("Hi" * 3, "Hi" + " " + "there", "a" in "banana", "z" not in "banana") #HiHiHi Hi there True True

#?5. What happens if you run s[0] = "J"? Explain the error. (Hint: strings are immutable.)
# s[0] = "J" #it is not possible to change a character in a specific place, because strings can't be changed (TypeError)

#?6. Print "She said "Hello"" correctly. Try it with escape characters, then with single and double quotes mixed.
# print("She said \"Hello\"")
# print('She said \"Hello\"')
# print("""She said \"Hello\"""")

#?7. Print three lines of text with a single print() using \n, and a tab-separated line using \t.
# print("i am a coder\ni am learning python\npython is very easy to learn") 
# print("Name\t\tAge\tCity")
# print("Ayushman\t22\tBangalore")

# Part 2: String methods
#8. Take a name from the user and print it in upper case, lower case, and title case.
# user_name = input("Enter your name: ")
# print(user_name.upper())
# print(user_name.lower())
# print(user_name.title())

#9. Remove the extra spaces from " hello world " using strip(). What do lstrip() and rstrip() do?
# message = " hello world "
# print(message.strip())
# print(message.lstrip()) #removes space at left
# print(message.rstrip()) #removes space from right

#10. Replace all "a" with "@" in "banana".
# word = "banana"
# print(word.replace("a", "@"))

#11. Count how many times "an" appears in "banana", and find the index of the first "n" using find(). What does find("z") return, and how is it different from index("z")?
# print(str.count("an"))
# print(str.find("n")) #returns the index of the given character
# print(str.find("z")) #returns -1, if no character exists
# print(str.index("l")) #ValueError: substring not found, if no value is available


#12. Check whether "python123".isalnum(), "python".isalpha(), "123".isdigit() and "Python".startswith("Py") are true.
# print("python123".isalnum()) #True
# print("python".isalpha()) #True
# print("123".isdigit()) #True
# print("Python".startswith("Py")) #True

#13. Split "red,green,blue" into a list using split(","), then join it back with " - " using join().
# s = "red,green,blue"
# parts = s.split(",")
# print(" - ".join(parts))


# Part 3: f-strings and formatting
#14. Take a name and age from the user and print My name is <name> and I am <age> years old. using an f-string.
# user_name = input("Enter your name: ")
# user_age = int(input("Enter your age: "))

# print(f"My name is {user_name} and I am {user_age} years old.")

#15. Print 3.14159265 rounded to 2 decimal places using an f-string.
# PI = 3.14159265
# print(f"{PI:.2f}")
#16. Print the number 1234567 with commas as thousands separators (f"{n:,}").
# print(f"{1234567:,}")

# Part 4: Conditional statements
#17. Take a number and print whether it is positive, negative, or zero.
# num = int(input("Enter a number: "))
# if(num > 0):
#     print("Number is positive")
# elif(num < 0):
#     print("Number is negative")
# else:
#     print("Number is zero")

#18. Take a number and print whether it is even or odd (now with if/else, finishing Day 1's Q21).
# if(num % 2 == 0):
#     print("Even")
# else:
#     print("Odd")

#19. Take three numbers and print the largest one, without using max().
# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# c = float(input("Enter third number: "))

# if(a == b and b == c):
#     print("Numbers are same")
# elif(a >= b  and a >= c):
#     print("First number is largest")
# elif(b >= a and b >= c):
#     print("Second number is largest")
# else:
#     print("Third number is largest")

#20. Take marks out of 100 and print the grade: 90+ is A, 75-89 is B, 50-74 is C, below 50 is Fail. Reject marks below 0 or above 100.
# marks = int(input("Enter marks: "))
# if(marks < 0 or marks > 100):
#     print("Invalid marks")
# elif(marks >= 90):
#     print("Grade A")
# elif(marks >= 75):
#     print("Grade B")
# elif(marks >= 50):
#     print("Grade C")
# else:
#     print("Fail")


#21. Check whether a year is a leap year (divisible by 4, but not by 100 unless also divisible by 400).
# year = int(input("Enter a year: "))
# if((year % 4 == 0 and year % 100 != 0) or year % 400 == 0):
#     print("Year is a leap year")
# else:
#     print("Not a leap year")

#22. Take a character and say whether it is a vowel or a consonant. Handle upper and lower case.
# letter = input("Enter a character (A-Z or a-z): ")
# if(len(letter) !=1 or not letter.isalpha()):
#     print("Please enter a single letter")
# elif(letter.lower() in "aeiou"):
#     print(f"Entered letter '{letter}' is a vowel")
# else:
#     print(f"Entered letter '{letter}' is a consonant")

#23. Predict the output: 

# Prints A and B. The two ifs are independent, so both conditions are checked.
# With elif, only A would print, because the chain stops at the first match.

# x = 5
# if x > 3:
#     print("A")
# if x > 1:
#     print("B")
# else:
#     print("C")

# 24. Use the ternary form: status = "adult" if age >= 18 else "minor". Rewrite Q18 with it.
# num = int(input("Enter number: "))
# result = "Even" if num % 2 == 0 else "Odd"
# print(f"{num} is {result}")


#-----------------------------------------------------------------------------------------------------------------------------
#! Part 5: Mini programs
#? 25. Palindrome check: take a string and print whether it reads the same backwards (use slicing).
word = input("Enter a word: ")
cleaned = word.lower().replace(" ", "")
if not word.strip():
    print("Please enter something")
elif(cleaned == cleaned[::-1]):
    print("Palindrome")
else:
    print("Not palindrome")

#-----------------------------------------------------------------------------------------------------------------------------
#? 26. Password check: ask for a password and print "Strong" if it has at least 8 characters and contains a digit. If not, print "Weak". (Try any(c.isdigit() for c in pw), or look up isalpha() and isalnum() and work it out another way.)
pw = input("Enter your password: ")
has_digit = any(char.isdigit() for char in pw)
if(len(pw) >= 8 and has_digit):
    print("Strong")
else:
    print("Weak")
    if(len(pw) < 8):
        print("- must be at least 8 character")
    if not has_digit:
        print("- must contain a digit")

#----------------------------------------------------------------------------------------------------------------------------
#? 27. Fix the bug from Day 1: go back to your bill splitter (Day 1 Q30) and add an if so it doesn't crash when the number of people is 0.
total_bill = float(input("Enter your bill: "))
num_of_people = int(input("Number of people must be at least 1: "))

if total_bill < 0:
    print("Bill cannot be negative")
elif num_of_people < 1:
    print("Number of people must be at least 1")
else:
    per_person = total_bill / num_of_people
    print(f"Each person pays ₹{per_person:.2f}")

#---------------------------------------------------------------------------------------------------------------------------
#? 28. Fix the bug from Day 1: make your seconds converter (Q28) reject negative input with a clear message.
total_seconds = int(input("Enter number of seconds: "))
hours = (total_seconds // 3600)
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60

if(total_seconds < 0):
    print("Time can't be negative")
else:
    print(f"{hours:02d}:{minutes:02d}:{seconds:02d}")

#-------------------------------------------------------------------------------------------------------------------------------
#? 29. Triangle check: take three side lengths and print whether they can form a valid triangle (sum of any two sides must exceed the third).
side1 = float(input("Enter first side: "))
side2 = float(input("Enter second side: "))
side3 = float(input("Enter third side: "))

if(side1 > 0 and side2 > 0 and side3 > 0 and (side1 + side2 > side3) and (side1 + side3 > side2) and side2 + side3 > side1):
    print("Valid triangle")
else:
    print("Invalid triangle")


#--------------------------------------------------------------------------------------------------------------------------------
#? 30. Simple login: store a correct username and password in variables, take both from the user, and print "Login successful" only if both match.

#Storing credentials
correct_username = "admin"
correct_password = "password123"

#get input from the user
username = input("Enter user name: ")
password = input("Enter password: ")

#compare user input against stored credentials
if(username == correct_username and password == correct_password):
        print("Login successful")
else:
    print("Invalid username or password")
