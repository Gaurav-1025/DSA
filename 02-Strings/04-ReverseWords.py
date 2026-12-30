s = "I Hello World"

words = []

left = len(s)
right = len(s) - 1

while right >= 0:
    if(s[right] == " "):
        words.append(s[right:left + 1])
        left = right
    right -= 1


words.append(s[0:left])
result = " ".join(words)

print(result)
