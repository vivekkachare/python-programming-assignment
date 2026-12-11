# 2. What is the difference between:

# a = 10 
# b = 10
# and 
# a = [10] 
# b = [10]
# Explain using id().

a = 10
b = 10

print(id(a))
print(id(b))

# 1. Variable a stores the integer value 10.
# 2. Variable b also stores the integer value 10.
# 3. Python commonly caches small integer values.
# 4. Both variables can refer to the same integer object.
# 5. Therefore, both variables generally have the same ID.


a = [10]
b = [10]

print(id(a))
print(id(b))

# Because lists are mutable and can be changed after creation, 
# Python creates separate objects for each list

# 1. Variable a stores a list containing 10.
# 2. Variable b also stores a list containing 10.
# 3. Both lists contain the same value.
# 4. But Python creates two separate list objects.
# 5. Therefore, both variables have different IDs.