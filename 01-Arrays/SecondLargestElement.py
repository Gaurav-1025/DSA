numbers = [10,5,20,8,9]

# numbers = []
if(len(numbers) == 0):
    print('There is no data')
else:
    largest = numbers[0]
    secondLargest = None
    for x in numbers:
        if x > largest:
            secondLargest ,largest = largest,x
        elif(x < largest and (secondLargest is None or x > secondLargest)):
            secondLargest =x

    if secondLargest is None:
        print('No distinct second largest number')
    else:
        print(secondLargest)

# if(len(numbers) == 0):
#     print("There is no data")
# else:
#     smallest = numbers[0]
#     for x in numbers:
#         if(x < smallest):
#             smallest = x
#     print(smallest)
        
# numbers = [50,55,89,60,-1,60]

# if(len(numbers) == 0):
#         print('There is no data')
# else:
#     largest = numbers[0]
#     for x in numbers:
#         if(x > largest):
#             largest = x
#     print(largest)
