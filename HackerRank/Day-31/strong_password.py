
# Time Complexity: O(n)
# Space Complexity: O(1)

def minimumNumber(n, password):
    numbers = "0123456789"
    lower_case = "abcdefghijklmnopqrstuvwxyz"
    upper_case = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    special_characters = "!@#$%^&*()-+"

    missing = 0

    if not any(char in numbers for char in password):
        missing += 1

    if not any(char in lower_case for char in password):
        missing += 1

    if not any(char in upper_case for char in password):
        missing += 1

    if not any(char in special_characters for char in password):
        missing += 1

    return max(missing, 6 - n)


n = int(input())
password = input()

print(minimumNumber(n, password))
