# Question — Count the words in a sentence.
# YOUR SOLUTION:

sentence = str(input("Enter Your Sentence: "))
word_list=sentence.split(" ")
count=0
for i in word_list:
    if i != "":
        count+=1
print(count)