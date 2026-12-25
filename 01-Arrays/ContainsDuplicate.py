# numbers = [4,1,2,7,2,1,7]

# seen = []

# DuplicateFound = False

# for x in numbers:
#     if(x in seen):
#         DuplicateFound = True
#         print(DuplicateFound)
#         break
#     else:
#         seen.append(x)

numbers = [4,1,2,7,2,1,7]

# seen = set()

# DuplicateFound = False

# for x in numbers:
#     if(x in seen):
#         DuplicateFound = True
#         print(DuplicateFound)
#         break
#     else:
#         seen.add(x)

def containsDuplicate(number):
    seen = set()

    for x in number:
        if(x in seen):
            return True
        seen.add(x)
    return False

print(containsDuplicate(numbers))
