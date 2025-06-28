def merge_sorted_lists(list1, list2):
    list1.extend(list2)
    for nums_one in range(len(list1)):
        for nums_two in range(nums_one, len(list1)):
            if list1[nums_two] < list1[nums_one]:
                list1[nums_two], list1[nums_one] = list1[nums_one], list1[nums_two]

    for video in list1:
        x = 0
        for video_2 in list1:
            if video == video_2:
                x += 1
        if x >= 2:
            for _ in range(x - 1):
                list1.remove(video)

    return list1

# Пример использования:
list1 = [1, 3, 5, 7, 9]
list2 = [2, 4, 5, 6, 8, 10]
merged = merge_sorted_lists(list1, list2)
print(merged)


