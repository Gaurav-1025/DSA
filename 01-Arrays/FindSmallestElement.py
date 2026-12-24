numbers = [10,20,5,40,15]

if(len(numbers) == 0):
    print("There is no data")
else:
    smallest = numbers[0]
    for x in numbers:
        if(x < smallest):
            smallest = x
    print(smallest)
        
