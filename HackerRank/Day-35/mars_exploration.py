# Time Complexity: O(n)
# Space Complexity: O(1)

def marsExploration(s):
    count = 0

    for i in range(len(s)):
        expected = "SOS"[i % 3]

        if s[i] != expected:
            count += 1

    return count