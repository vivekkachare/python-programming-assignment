# Q7. Why does the input() function always return a string? How can you convert it to another data type?
# Answer:


# 1. The input() function is used to accept data from the user.
# 2. Python always treats the input received through input() as a string.
# 3. Even if the user enters a number, Python considers it text.
# 4. We can use type conversion functions to convert it into another data type.


a = input("Enter a number: ")

print(type(a))

b = int(a)

print(type(b))