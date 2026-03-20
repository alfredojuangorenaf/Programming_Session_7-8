print(dir("x")) # all string methods
print(help("x".capitalize))
s = "bob ATE piZZA"
print(s.capitalize())

print(s.count("A")) # prints number of capital A's in string
s = "banana and another ana + ana again" #3 ana
print(s.count("ana"))

# find finds the position of the first occurrence
s = "banana"
print(s.find("ana")) # ana is found from position 1, remember we start from 0
print(s.find("ana", 2))  # starts looking from position 2, therefore it finds the 2nd ana that starts in position 3

# replace, replace is string inside string
print(s.replace("ana", "BOB"))

s = "I, like: to go out!"
print(s.split(" "))

# remove punctuation from a sentence and extract words
punct = ",.!:"
for c in punct:
    s = s.replace(c, "")
print(s.split()) #split returns a list of multiple strings