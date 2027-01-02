# Question — Check whether a word is a palindrome.
# SOLUTION:

word = input("Enter a Word: ").lower()
reverse="".join(reversed(word))
if reverse==word:
    print("YES")
else:
    print("NO")