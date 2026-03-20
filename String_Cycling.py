s = "ABCDEFGHIJKLMNOP"

# index is also a very basic slice
print(s[1])
print(s[1:3]) # from position 1 to 3 (excluded)
print(s[5:9]) # prints characters 5-8
print(s[:7]) # from the beginning to 7th (excluded)
print(s[4:]) # from position 4 to the end
print(s[:]) # all of it
print(s[::2]) # all of it in steps of two
print(s[:10:3])  # ADGJ, start from beginning, all the way to position 10, in increments of 3
print(s[::-1]) # reversed string, increment of -1 gives reversed string