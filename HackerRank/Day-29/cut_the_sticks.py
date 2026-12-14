
# Time Complexity: O(n log n)
# Space Complexity: O(1) auxiliary space (excluding output)

def cutTheSticks(arr):
    arr.sort()
    result = []
    n = len(arr)

    for i in range(n):
        if i == 0 or arr[i] != arr[i - 1]:
            result.append(n - i)

    return result


n = int(input())
arr = list(map(int, input().split()))

print(*cutTheSticks(arr), sep="\n")
