arr = [10, 25, 5, 40, 15]


def findSecondLarge(arr):
    max = 0
    secondMax = 0
    for n in arr:
        if n > max:
            secondMax = max
            max = n
        elif n > secondMax and n != max:
            secondMax = n
    return secondMax


print(findSecondLarge(arr))
