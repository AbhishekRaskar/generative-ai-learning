nums = [3, 1, 1, 2, 2, 5, 4]
new_dict = {}
for n in nums:
    if n in new_dict:
        new_dict[n] += 1
    else:
        new_dict[n] = 1

for el in new_dict:
    if new_dict[el] > 1:
        print(el)
