# Time Complexity: O(n log n + m log m)
# Space Complexity: O(n + m) - Python sorting

def getMoneySpent(keyboards, drives, b):
    keyboards.sort()
    drives.sort()

    i = 0
    j = len(drives) - 1
    max_spent = -1

    while i < len(keyboards) and j >= 0:
        total = keyboards[i] + drives[j]

        if total > b:
            j -= 1
        else:
            max_spent = max(max_spent, total)
            i += 1

    return max_spent


# Function Call
keyboards = [40, 50, 60]
drives = [5, 8, 12]
b = 60

print(getMoneySpent(keyboards, drives, b))