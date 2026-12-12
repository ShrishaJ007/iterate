
# Time Complexity: O(d)
# Space Complexity: O(1)
# d = number of digits in n

def findDigits(n):
    num = n
    count = 0

    while num > 0:
        digit = num % 10

        if digit != 0 and n % digit == 0:
            count += 1

        num //= 10

    return count


n = int(input())
print(findDigits(n))
