strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = {}
    
for word in strs:
    key = "".join(sorted(word))
    if(key in groups):
        groups[key].append(word)
    else:
        groups[key] = [word]

            
print(groups)