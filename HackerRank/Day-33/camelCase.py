
# Time Complexity: O(n)
# Space Complexity: O(1)

def camelcase(s):
    count = 1

    for char in s:
        if 'A' <= char <= 'Z':
            count += 1

    return count


s = input()
print(camelcase(s))
