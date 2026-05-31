number = 1
n = int(input("Which number do you want for a multiplication table?:"))
for i in range (10):
    print (n, "*", number, "=" ,n*number)
    number = number+1