import random

file_handle = open("wisewords.txt","r")
contents = file_handle.read()
contents = contents.split("\n")

quantity = len(contents) - 1

random_index = random.randint(0,quantity)

wiseword = contents[random_index]

print("Today's proverb:")
print(wiseword)