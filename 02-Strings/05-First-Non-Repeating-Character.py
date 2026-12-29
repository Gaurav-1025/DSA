s = "swiss"
frequency ={}


for char in s:
    if(char in frequency):
        frequency[char] += 1
    else:
        frequency[char] = 1 

for key,value in frequency.items():
    if(value == 1):
        print(key ," : ",value)
        break
else:
    print("No non-repeating character")
