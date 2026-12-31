nums = [1,1,1,2,2,3,4,4]
frequency ={}

for num in nums:
    if(num in frequency):
        frequency[num] += 1
    else:
        frequency[num] = 1 

result = sorted(frequency.items(),key=lambda x:x[1],reverse=True)

k = 2

numbers = [pair[0] for pair in result[:k]]
print(numbers)