numbers = [0,1,0,3,12]

j = 0

for i in range(len(numbers)):
    currentElement = numbers[i]
    if(not currentElement == 0):
        numbers[i],numbers[j] = numbers[j],numbers[i]
        j += 1

print(numbers)
