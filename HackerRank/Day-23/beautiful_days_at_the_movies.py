
# Time Complexity: O((j - i + 1) * d)
# Space Complexity: O(1)
# d = number of digits in a day number

def beautifulDays(i, j, k):
    count = 0

    for day in range(i, j + 1):
        num = day
        reversed_num = 0

        while num > 0:
            digit = num % 10
            reversed_num = reversed_num * 10 + digit
            num //= 10

        difference = abs(day - reversed_num)

        if difference % k == 0:
            count += 1

    return count


i, j, k = map(int, input().split())

print(beautifulDays(i, j, k))
