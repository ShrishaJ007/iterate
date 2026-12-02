
# Time Complexity: O(1) per test case
# Space Complexity: O(1)

def catAndMouse(x, y, z):
    cat_a = abs(x - z)
    cat_b = abs(y - z)

    if cat_a < cat_b:
        return "Cat A"

    elif cat_b < cat_a:
        return "Cat B"

    else:
        return "Mouse C"


q = int(input())

for _ in range(q):
    x, y, z = map(int, input().split())
    print(catAndMouse(x, y, z))
