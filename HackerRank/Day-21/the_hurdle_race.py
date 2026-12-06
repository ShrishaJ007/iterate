
# Time Complexity: O(n)
# Space Complexity: O(1)

def hurdleRace(k, height):
    max_height = 0

    for h in height:
        if h > max_height:
            max_height = h

    if max_height > k:
        return max_height - k

    return 0


n, k = map(int, input().split())
height = list(map(int, input().split()))

print(hurdleRace(k, height))
