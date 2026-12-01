
# 1. Binary Search
def binary_search(arr, target):
    i = 0
    j = len(arr) - 1

    while i <= j:
        mid = i + (j - i) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            i = mid + 1

        else:
            j = mid - 1

    return -1

# Time Complexity: O(log n)
# Space Complexity: O(1)


# 2. First Occurrence
def first_occurrence(arr, target):
    i = 0
    j = len(arr) - 1
    result = -1

    while i <= j:
        mid = i + (j - i) // 2

        if arr[mid] == target:
            result = mid
            j = mid - 1

        elif arr[mid] < target:
            i = mid + 1

        else:
            j = mid - 1

    return result

# Time Complexity: O(log n)
# Space Complexity: O(1)


# 3. Last Occurrence
def last_occurrence(arr, target):
    i = 0
    j = len(arr) - 1
    result = -1

    while i <= j:
        mid = i + (j - i) // 2

        if arr[mid] == target:
            result = mid
            i = mid + 1

        elif arr[mid] < target:
            i = mid + 1

        else:
            j = mid - 1

    return result

# Time Complexity: O(log n)
# Space Complexity: O(1)


# 4. Count Occurrences
def count_occurrences(arr, target):
    first = first_occurrence(arr, target)
    last = last_occurrence(arr, target)

    if first == -1:
        return 0

    return last - first + 1

# Time Complexity: O(log n) + O(log n) = O(log n)
# Space Complexity: O(1)


# Input
n = int(input("Enter array length: "))
arr = list(map(int, input("Enter sorted array: ").split()))
target = int(input("Enter target: "))


# Output
print("Normal Binary Search:", binary_search(arr, target))
print("First Occurrence:", first_occurrence(arr, target))
print("Last Occurrence:", last_occurrence(arr, target))
print("Total Occurrences:", count_occurrences(arr, target))
