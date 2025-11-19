def unique_pairs(nums, target):
    seen = set()
    pairs = set()
    for num in nums:
        complement = target - num
        if complement == num:
            pairs.add((num, complement))
        elif complement in seen:
            pairs.add(tuple(sorted((num, complement))))
        seen.add(num)
    return list(pairs)

numbers = [2, 4, 3, 5, 7, 8, -1]
target = 6
result = unique_pairs(numbers, target)
print(result)