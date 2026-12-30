strs = ["flower","flow","flight"]

prefix = strs[0]

for word in strs[1:]:
    for i in range(min(len(prefix), len(word))):
        if word[i] != prefix[i]:
            prefix= prefix[:i]
            print("No character matching character prefix")
            break
    if(len(prefix) > len(word)):
        prefix =prefix[:len(word)]

print(prefix)