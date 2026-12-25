nums = [3, 1, 5, 4]

# ----- 1 way -----
# obj = {}
# for num in nums:
#     obj[num] = True
#
# n = len(nums) + 1
# for i in range(1, n + 1):
#     if i not in obj:
#         print(i)
#         break

# ----- 2nd way -----
n = len(nums) + 1
total = n * (n + 1) // 2
print(total)
missing_sum = total - sum(nums)
print(missing_sum)
