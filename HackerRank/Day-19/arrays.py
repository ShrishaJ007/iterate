
# ==========================================
# 1. FIND DUPLICATES - BRUTE FORCE
# Time Complexity: O(n^2)
# Space Complexity: O(n) for result list
# ==========================================

def find_duplicates_brute(arr):
    duplicates = []

    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j]:
                if arr[i] not in duplicates:
                    duplicates.append(arr[i])

    return duplicates


# ==========================================
# 2. FIND DUPLICATES - OPTIMIZED (SETS)
# Time Complexity: O(n) average
# Space Complexity: O(n)
# ==========================================

def find_duplicates_optimized(arr):
    seen = set()
    duplicates = set()

    for num in arr:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return list(duplicates)


# ==========================================
# 3. SECOND LARGEST ELEMENT
# Time Complexity: O(n)
# Space Complexity: O(1)
# ==========================================

def second_largest(arr):
    largest = float('-inf')
    second = float('-inf')

    for num in arr:
        if num > largest:
            second = largest
            largest = num

        elif largest > num > second:
            second = num

    return second if second != float('-inf') else -1


# ==========================================
# 4. SECOND SMALLEST ELEMENT
# Time Complexity: O(n)
# Space Complexity: O(1)
# ==========================================

def second_smallest(arr):
    smallest = float('inf')
    second = float('inf')

    for num in arr:
        if num < smallest:
            second = smallest
            smallest = num

        elif smallest < num < second:
            second = num

    return second if second != float('inf') else -1


# ==========================================
# 5. MOVE ZEROES - BRUTE FORCE
# Time Complexity: O(n)
# Space Complexity: O(n)
# Maintains relative order
# ==========================================

def move_zeroes_brute(arr):
    temp = []

    for num in arr:
        if num != 0:
            temp.append(num)

    zero_count = len(arr) - len(temp)

    for _ in range(zero_count):
        temp.append(0)

    return temp


# ==========================================
# 6. MOVE ZEROES - OPTIMIZED (TWO POINTERS)
# Time Complexity: O(n)
# Space Complexity: O(1)
# Maintains relative order
# ==========================================

def move_zeroes_optimized(arr):
    i = 0

    for j in range(len(arr)):
        if arr[j] != 0:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    return arr


# ==========================================
# INPUT
# ==========================================

n = int(input("Enter array length: "))
arr = list(map(int, input("Enter array elements: ").split()))


# ==========================================
# OUTPUT
# ==========================================

print("\n--- FIND DUPLICATES ---")
print("Brute Force:", find_duplicates_brute(arr))
print("Optimized:", find_duplicates_optimized(arr))

print("\n--- SECOND LARGEST ---")
print(second_largest(arr))

print("\n--- SECOND SMALLEST ---")
print(second_smallest(arr))

print("\n--- MOVE ZEROES ---")
print("Brute Force:", move_zeroes_brute(arr))
print("Optimized:", move_zeroes_optimized(arr.copy()))
