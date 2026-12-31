# numbers = [6,1,2,2,1,3]


# uniqueNumbers = []

# if(len(numbers) == 0):
#     print("There is no data")
# else:
#     for i in range(len(numbers)):
#         currentElement = numbers[i]  #Accessing through index of current element
#         previousElement = numbers[i-1] #Accessing through index of previous element
#         if(i == 0):
#             uniqueNumbers.append(currentElement)
#         elif(not currentElement == previousElement):
#             uniqueNumbers.append(currentElement)
#     print(uniqueNumbers)
numbers = [1,1,2,2,3,3,4]
j = 0
print(numbers[:4])
for i in range(1, len(numbers)):
    if(not numbers[i] == numbers[j]):
        j += 1
        numbers[j] = numbers[i]
    elif(numbers[i] == numbers[j]):
        continue
print(numbers[:j+1])
print(j+1)
