nums = [2,7,11,15]
target_number = 9
visited = {}

for index, x in enumerate(nums):
    required_number = target_number - x
    if(required_number not in visited):
        visited[x] = index
    else:
        result = [visited.get(required_number),index]
        print(result)