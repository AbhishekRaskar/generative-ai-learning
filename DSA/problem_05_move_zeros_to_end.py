arr = [0, 1, 0, 3, 12]
i = 0
j = len(arr) - 1
while i < j:
    if arr[i] == 0:
        if arr[j] != 0:
            [arr[i], arr[j]] = [arr[j], arr[i]]
        j -= 1
    else:
        i += 1

print(arr)
