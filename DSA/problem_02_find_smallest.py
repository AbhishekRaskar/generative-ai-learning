arr = [10, 5, 30, 2, 15]


def findSecondLarge(arr):
    min = arr[0]
    for n in arr:
        if n < min:
            min = n
    return min


print(findSecondLarge(arr))
