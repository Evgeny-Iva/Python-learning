# TODO здесь писать код
def hoare_partition(arr, low, high):
    pivot = arr[low]
    i = low - 1
    j = high + 1

    while True:
        i += 1
        while arr[i] < pivot:
            i += 1

        j -= 1
        while arr[j] > pivot:
            j -= 1

        if i >= j:
            return j

        arr[i], arr[j] = arr[j], arr[i]

def quick_sort(arr, low, high): 
    if low < high:
        p = hoare_partition(arr, low, high)
        quick_sort(arr, low, p)
        quick_sort(arr, p + 1, high)

# Пример использования:
array = [5, 8, 9, 4, 2, 9, 1, 8]
quick_sort(array, 0, len(array) - 1)
print("Отсортированный массив:", array)
def hoare_partition(arr, low, high):
    pivot = arr[low]
    i = low - 1
    j = high + 1

    while True:
        i += 1
        while arr[i] < pivot:
            i += 1

        j -= 1
        while arr[j] > pivot:
            j -= 1

        if i >= j:
            return j

        arr[i], arr[j] = arr[j], arr[i]

def quick_sort(arr, low, high): 
    if low < high:
        p = hoare_partition(arr, low, high)
        quick_sort(arr, low, p)
        quick_sort(arr, p + 1, high)

# Пример использования:
array = [5, 8, 9, 4, 2, 9, 1, 8]
quick_sort(array, 0, len(array) - 1)
print("Отсортированный массив:", array)
