# Time Complexity: O(n)
# Space Complexity: O(1)

def countingValleys(steps, path):
    altitude = 0
    valleys = 0

    for step in path:
        if step == 'U':
            altitude += 1

            if altitude == 0:
                valleys += 1

        else:
            altitude -= 1

    return valleys


steps = 8
path = "UDDDUDUU"

print(countingValleys(steps, path))