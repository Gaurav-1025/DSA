numbers = [1,2,3,4,5,6,7,8,9]

lastIndex = len(numbers) -1
firstIndex = 0

# print(numbers[length-1])
# print(length)
while firstIndex < lastIndex:
    numbers[firstIndex],numbers[lastIndex] = numbers[lastIndex],numbers[firstIndex]
    firstIndex +=1
    lastIndex-=1
print(numbers)
