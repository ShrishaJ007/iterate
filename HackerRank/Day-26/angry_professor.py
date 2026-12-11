
# Time Complexity: O(n)
# Space Complexity: O(1)

def angryProfessor(k, a):
    on_time = 0

    for arrival in a:
        if arrival <= 0:
            on_time += 1

    return "NO" if on_time >= k else "YES"
