
# Time Complexity: O(n)
# Space Complexity: O(n)

def caesarCipher(s, k):
    result = []
    k %= 26

    for char in s:
        if 'a' <= char <= 'z':
            result.append(chr((ord(char) - ord('a') + k) % 26 + ord('a')))

        elif 'A' <= char <= 'Z':
            result.append(chr((ord(char) - ord('A') + k) % 26 + ord('A')))

        else:
            result.append(char)

    return ''.join(result)


n = int(input())
s = input()
k = int(input())

print(caesarCipher(s, k))
