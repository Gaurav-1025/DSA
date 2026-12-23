numbers = [10,20,5,40,15]

n1 = 0
for x in numbers:
    if(x > n1):
        n1 = x
    elif(n1 > x):
        x = n1


print(x)

