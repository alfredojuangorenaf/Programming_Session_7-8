text = "Hello World"
print(text)
text = 'Hello World 2' # single vs double quotes
print(text)

# strings are scalar i.e. we can take out items form the string

print(text[4]) #index starts from zero
print(len(text)) #length count starts from 1, spaces are included in the count
text = ""
print(len(text))

text = "Bob"
print(text[-1]) # Last character in the string, -1 is always the last in the string, -2 2nd last and on
print(text[-3])
# print(text[3]) # Exception: IndexError => a position that does not exist
print(text[6//3])  # TWo forward // gives answer as integer:)


#you can add two strings
s1 = "hello "
s2 = "bye"
print(s1 + s2)
print(s1 * 4) #you can multiply strings by integer

# string is iterable, you can use for over it
s1 = "Hello my name is bob"
for c in s1:
    print(c)

s1 = "I like to give hi fives"
# print this string but replace i with y
# Y lyke to gyve hy fyves
s1_new = ""
for c in s1:
    if c == "i":
        s1_new += "y"
    elif c == "I":
        s1_new += "Y"
    else:
        s1_new = s1_new + c
print(s1_new)

s1 = "I like to give hi fives"
for c in s1:
    if c == "i":
        print("y", end="")
    elif c == "I":
        print("Y", end="")
    else:
        print(c, end="")
print()
