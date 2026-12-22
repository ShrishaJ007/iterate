# Time Complexity: O(n)
# Space Complexity: O(1)

def funnyString(s):
    n = len(s)

    for i in range(1, n):
        original = abs(ord(s[i]) - ord(s[i - 1]))
        reversed_diff = abs(ord(s[n - i]) - ord(s[n - i - 1]))

        if original != reversed_diff:
            return "Not Funny"

    return "Funny"