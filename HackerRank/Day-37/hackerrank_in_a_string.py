# Time Complexity: O(n)
# Space Complexity: O(1)

def hackerrankInString(s):
    target = "hackerrank"
    j = 0

    for char in s:
        if j < len(target) and char == target[j]:
            j += 1

    return "YES" if j == len(target) else "NO"