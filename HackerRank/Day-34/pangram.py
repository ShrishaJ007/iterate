
# Time Complexity: O(n)
# Space Complexity: O(1)

def pangrams(s):
    letters = set()

    for char in s.lower():
        if 'a' <= char <= 'z':
            letters.add(char)

    return "pangram" if len(letters) == 26 else "not pangram"


s = input()
print(pangrams(s))
