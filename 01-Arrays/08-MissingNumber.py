numbers = [1,2,3,4]

def missingnumber(numbers):
    Expected_Sum = len(numbers)
    expected_sum = Expected_Sum*(Expected_Sum + 1)//2
    print("Expected Sum: ",expected_sum)
    actual_sum = 0
    for x in numbers:
        actual_sum += x
    print("Actual Sum: ",actual_sum)
    missingNumber = expected_sum - actual_sum
    return missingNumber

print(missingnumber(numbers))
