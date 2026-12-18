s = {1,2,3,3,3,4,5,6,0,6,89,23}
print(s)

# empty set 
s = set()
print(s)

# diff types 
s = {1, "abc", (1, 2)}
print(s)

# add elements
s.add(55)
print(s)

# Adding Multiple Elements

s.update([5,6,3,88])
print(s)


# remove 
s.remove(55)
print(s)


# Membership Testing

print(6 in s)
print(600 in s)



# Set Operations
a = {1,2,3,4,5}
b={4,5,6,7,8,9}
print("union: ",a|b)
print("intersection : ",a&b)
print("diff : ",a-b)
print("Symmetric Difference : ",a^b)
