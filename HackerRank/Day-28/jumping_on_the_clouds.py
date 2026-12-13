
# Time Complexity: O(n / k)
# Space Complexity: O(1)

def jumpingOnClouds(c, k):
    n = len(c)
    position = 0
    energy = 100

    while True:
        position = (position + k) % n
        energy -= 1

        if c[position] == 1:
            energy -= 2

        if position == 0:
            break

    return energy


n, k = map(int, input().split())
c = list(map(int, input().split()))

print(jumpingOnClouds(c, k))
