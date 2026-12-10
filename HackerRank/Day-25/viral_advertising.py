# Time Complexity: O(n)
# Space Complexity: O(1)

def ViralAdvertising(n):
    shared = 5
    cumulative = 0

    for _ in range(n):
        liked = shared // 2
        cumulative += liked
        shared = liked * 3

    return cumulative

n = int(input())
print(viralAdvertising(n))

