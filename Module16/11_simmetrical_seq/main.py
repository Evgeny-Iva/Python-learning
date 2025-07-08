def inversia(nums):
    for one in range(len(nums)):
        for two in range(one, len(nums)):
            nums[two], nums[one] = nums[one], nums[two]
    return nums

def my_sequence(nums):
    nums_original = []
    nums_original.extend(nums)
    sequence = []
    count = len(nums)
    score = 0
    print('Последовательность:', nums)
    for num in nums_original:
        nums = []
        nums.extend(nums_original)
        inversia(nums)

        if nums_original != nums:
            nums_original.insert(count, num)
            sequence.insert(0, num)
            score += 1
        else:
            break
    return score, sequence

nums = [1, 2, 3, 4, 4]
score, sequence = my_sequence(nums)
print('Нужно приписать чисел:', score)
print('Сами числа:', sequence)