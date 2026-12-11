# Q4. What is the purpose of getsizeof()? Why is memory size different for different data types?

# The getsizeof() function is used to calculate the memory size occupied by an object in bytes.

# It is available in the sys module.

import sys

a = 10
b = "Hello"


print(sys.getsizeof(a))
print(sys.getsizeof(b))


# 1. import sys – Imports the sys module.
# 2. sys.getsizeof() – Returns the memory size of an object in bytes.
# 3. Integer, string, and list have different memory requirements.
# 4. Different data types have different internal structures.
# 5. Therefore, their memory sizes are different.