# Question — Print the first and last characters of a word.
# SOLUTION:

word = input("Enter a Word: ").strip()
box=[]
for i in word:
    box.append(i)
print(f"First Character is {box[0]}")
print(f"Last Character is {box[-1]}")