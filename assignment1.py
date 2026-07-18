#original code

# def add_numbers(a, b):
#     return a + b
# print(add_numbers(5, 10))

# Errors: 

# Correction/Improvement: The function assumes a and b are numbers. If a user passes a string,
# it will concatenate them instead of adding them. To make this robust, you can add type 
# hinting.

# Improved Code:
#     def add_numbers(a: int, b: int) -> int:
#     return a + b
# print(add_numbers(5, 10))




# task 2

# name = "Alice"
# print("Hello, " + name)

# Correction/Improvement: While + string concatenation works, using f-strings (formatted string literals) is considered the modern, more readable, and performant standard in Python.

# Improved Code: 
#     name = "Alice"
#     print(f"Hello, {name}") 



# task 3
# # Original
# for i in range(5)
#     print("Number:", i)
# Identified Error: Syntax Error. The for loop statement is missing a colon (:) at the end of the line.

# Corrected Code:
#     for i in range(5):
#         print("Number:", i) 




task 4
# Original
# my_list = [1, 2, 3, 4, 5]
# print("The fifth element is: " + my_list[5])
# Identified Errors:

# IndexError: Python lists use zero-based indexing. A list with 5 elements has valid indices from 0 to 4. Index 5 is out of bounds.

# TypeError: You cannot directly concatenate a string ("The fifth element is: ") and an integer (my_list[4]) using the + operator.

# Corrected Code:
#     my_list = [1, 2, 3, 4, 5]
#     print(f"The fifth element is: {my_list[4]}")    


task 5

# Original
#   def greet(name):
# print("Hello " + name)
# greet("Bob")
# Identified Error: IndentationError. The code inside the function body (print(...)) is not indented, and the initial definition line has accidental leading whitespace.

# Corrected Code:
#     def greet(name):
#         print("Hello " + name)
#     greet("Bob")



task 6
# Original
# age = input("Enter your age: ")
# if age >= 18:
#     print("You are eligible to vote.")
# else:
#     print("You are not eligible to vote.")
# Identified Error: TypeError. The input() function always reads user input as a string data type. You cannot compare a string (age) to an integer (18) using the >= operator.

# Corrected Code:
#     age = int(input("Enter your age: "))
#     if age >= 18:
#         print("You are eligible to vote.")
#     else:
#         print("You are not eligible to vote.")

task 7
# Original
# def multiply(a, b):
# result = a * b
# return result
# print(multiply(4, 5))
# Identified Error: IndentationError. Just like Snippet 5, the statements inside the function block (result = ... and return ...) are missing their required indentation.

# Corrected Code:
#     def multiply(a, b):
#         result = a * b
#         return result
#     print(multiply(4, 5))


task 8
# Original
# count = 10
# while count > 0
#     print(count)
#     count -= 1
# print("Countdown complete!")
# Identified Error: Syntax Error. The while loop statement is missing a colon (:) at the end of the condition line.

# Corrected Code:
#     count = 10
#     while count > 0:
#         print(count)
#         count -= 1
#     print("Countdown complete!")