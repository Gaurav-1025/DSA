numbers = [1,5,3,6,6]

for i in range(len(numbers) - 1):
    current = numbers[i]
    nextElement = numbers[i + 1]
    if(current > nextElement):
        print("Array is not sorted")
        break
else:
    print("Array is sorted")