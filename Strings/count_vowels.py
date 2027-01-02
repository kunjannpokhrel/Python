# Question — Count the vowels in a sentence.
# SOLUTION:

word = input("Enter a Word: ").lower()
count=0
vowels="aeiou"
for i in word:
    if i in vowels and i.isalpha():
        count+=1
print(count)