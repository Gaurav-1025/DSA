s = "madam"

# s="hello"

left = 0
right = len(s) - 1

while left < right:
    if (s[left] != s[right]):
        print("String in not palindrome")
        break
    else:
        left += 1
        right -= 1
else:
    print("String is palindrome")


