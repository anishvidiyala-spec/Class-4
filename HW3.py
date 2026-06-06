num = int(input("Enter a number: "))
steps = 0

while num > 0:
    num -= 3
    steps += 1

print("Total steps taken:", steps)