#!python
number = int(input("Enter a number\n"))
for i in range(0, 10):
    result = i * number
    print(f"{i} * {number} = {result}")