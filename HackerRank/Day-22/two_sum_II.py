
# Time Complexity: O(n)
# Space Complexity: O(1)

def twoSum(numbers, target):
    i = 0
    j = len(numbers) - 1

    while i < j:
        total = numbers[i] + numbers[j]

        if total == target:
            return [i + 1, j + 1]

        elif total < target:
            i += 1

        else:
            j -= 1
