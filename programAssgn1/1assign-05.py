# Q5. Predict the output and explain why this happens.


b = 10
a = 10

print(id(a) == id(b))

print(id(a))
print(id(b))

# 1. First, variable b stores the value 10.
# 2. Then, variable a also stores the value 10.
# 3. Python commonly caches small integer objects.
# 4. Both variables can refer to the same integer object.
# 5. Therefore, both id(a) and id(b) generally return the same ID.