s = "anagram"
t = "nagaram"

# s = "rat"
# # t = "cars"

# s = "rat"
# t = 'mat'

def anagram():
    frequency ={}
    if(len(s) != len(t)):
        print("It is not anagram")
        return False
    else:
        for char in s:
            if(char in frequency):
                frequency[char] += 1
            else:
                frequency[char] = 1 
        # print(frequency)
        for char2 in t:
            if(char2 in frequency):
                frequency[char2] -=1
            else:
                frequency[char2] = 1
        for value in frequency.values():
            if(not value == 0):
                return False
        
        return True

            
print(anagram())
