# Question — Count the consonants in a sentence.
# SOLUTION:

word = input("Enter a Word: ").lower()
count=0
vowels="aeiou"
for i in word:
    if i not in vowels and i.isalpha():
        count+=1
print(count)