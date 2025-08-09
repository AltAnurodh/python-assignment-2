# Get numbers from user
nums = ()
n = int(input("Enter how many numbers: "))

for _ in range(n):
    num = int(input("Enter a number: "))
    nums += (num,)  # add as tuple

# Calculate and show results
print("Numbers:", nums)

# Average
print("Average:", sum(nums) / n)

# Median
sorted_nums = sorted(nums)
mid = n // 2
if n % 2 == 0:
    median = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
else:
    median = sorted_nums[mid]
print("Median:", median)

# Mode
counts = {}
for num in nums:
    counts[num] = counts.get(num, 0) + 1

max_count = max(counts.values())
mode = [num for num, cnt in counts.items() if cnt == max_count]
print("Mode:", mode)
