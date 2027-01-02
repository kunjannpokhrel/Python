# Question — Print each character of a string on a separate line.
# SOLUTION:

word = input("Enter a Word: ")
for i in word:
    if i.isalpha():
        print(i)