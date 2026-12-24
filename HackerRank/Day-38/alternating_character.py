# Time Complexity: O(n)
# Space Complexity: O(1)

def alternatingCharacters(s):
    count = 0

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1

    return count