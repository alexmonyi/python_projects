#used when we know how many times we want to repeat a block of code
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

#looping through a string
for char in "banana":
    print(char)

#Loop with range() function-repeats a block of code a specific number of times
for i in range(5):
    print(i)

#range() function with start and end values
for i in range(1, 6):
    print(i)
#range() function with start, end and step values
for i in range(0, 10, 2):
    print(i)
#looping through a list with index
fruits = ["apple", "banana", "cherry"]
for i in range(len(fruits)):
    print(fruits[i])