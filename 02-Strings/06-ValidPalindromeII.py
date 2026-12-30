s = "abca"

def isPalindrome(s,left,right):
    while left < right:
        if (s[left] != s[right]):
            return False
        else:
            left += 1
            right -= 1
    else:
        return True

def validPalindrome(s):
    left = 0
    right = len(s) - 1
    while left < right:
        if (s[left] != s[right]):
            # Deletion Logic
            # Option 1: Skip left character
            option1 = isPalindrome(s, left + 1, right)

            # Option 2: Skip right character
            option2 = isPalindrome(s, left, right - 1)
            return option1 or option2
                
        else:
            left += 1
            right -= 1
    return True

print(validPalindrome(s))