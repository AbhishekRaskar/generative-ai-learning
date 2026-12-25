arr = [10, 25, 5, 40, 15]


def findLarge(arr):
    max = arr[0]
    for n in arr:
        if n > max:
            max = n
    return max


print(findLarge(arr))
