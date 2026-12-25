arr = [1, 2, 3, 4, 5]


def reverseArr(arr):
    i = 0
    j = len(arr) - 1
    while i < j:
        # 1st way
        # temp = arr[i]
        # arr[i] = arr[j]
        # arr[j] = temp

        # 2nd way
        # [arr[i], arr[j]] = [arr[j], arr[i]]

        # 3rd way
        arr[i] = arr[i] + arr[j]
        arr[j] = arr[i] - arr[j]
        arr[i] = arr[i] - arr[j]
        i += 1
        j -= 1
    return arr


print(reverseArr(arr))
