s = "cat"
# s[0] = "r"
s = "r" + s[1:]
print(s)

s1 = "bob"
s2 = "banana"
print(s1 < s2)

s1 = "BOB"
s2 = "bob"
print(s1 > s2) #Capital letters are lower than lowercase


# in operator checks if a string is part of another
print("ana" in "banana") #True
print("Ana" in "banana") #False