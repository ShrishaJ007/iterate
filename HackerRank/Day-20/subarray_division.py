
# Time Complexity: O(n)
# Space Complexity: O(1)

def birthday(s, d, m):
    count = 0
    window_sum = 0

    for i in range(m):
        window_sum += s[i]

    if window_sum == d:
        count += 1

    for i in range(m, len(s)):
        window_sum += s[i]
        window_sum -= s[i - m]

        if window_sum == d:
            count += 1

    return count


# Input
n = int(input())
s = list(map(int, input().split()))
d, m = map(int, input().split())

print(birthday(s, d, m))
