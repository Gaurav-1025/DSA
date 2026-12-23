# numbers = [10,20,5,40,15]

# num = sorted(numbers)

# print(num)
# n1 = 0
# for x in num:
#     if(x > n1):
#         n1 = x
#     elif(n1 > x):
#         x = n1


# print(x)


# numbers = [10,20,5,40,15]
numbers = [50,55,89,60,-1,60]

largest = numbers[0]

for x in numbers:
    if(x > largest):
        largest = x

print(largest)