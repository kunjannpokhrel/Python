# Question — Count how many times the letter a appears in a string.
# SOLUTION:
word = input("Enter a Word: ").lower()
count=0
letter = "a"
for i in word:
    if i in letter and i.isalpha():
        count+=1
print(count)