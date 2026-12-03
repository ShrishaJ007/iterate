
# Time Complexity: O(1) per test case
# Space Complexity: O(1)

def saveThePrisoner(n, m, s):
    return (s + m - 2) % n + 1


t = int(input())

for _ in range(t):
    n, m, s = map(int, input().split())
    print(saveThePrisoner(n, m, s))
