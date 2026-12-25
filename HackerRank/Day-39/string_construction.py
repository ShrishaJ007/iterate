# Approach 1: Using Set
# Time Complexity: O(n)
# Space Complexity: O(k)

def stringConstruction_set(s):
    unique = set()

    for char in s:
        unique.add(char)

    return len(unique)


# Approach 2: Using Dictionary
# Time Complexity: O(n)
# Space Complexity: O(k)

def stringConstruction_dict(s):
    unique = {}
    count = 0

    for char in s:
        if char not in unique:
            unique[char] = True
            count += 1

    return count


# Testing
s = "abcabc"

print("Using Set:", stringConstruction_set(s))
print("Using Dictionary:", stringConstruction_dict(s))