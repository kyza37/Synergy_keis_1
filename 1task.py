def sum_negative_between_min_max(arr):
    if not arr:
        return 0

    # Индексы первого вхождения минимума и максимума
    min_idx = 0
    max_idx = 0
    for i in range(1, len(arr)):
        if arr[i] < arr[min_idx]:
            min_idx = i
        if arr[i] > arr[max_idx]:
            max_idx = i

    # Границы интервала (левый и правый индексы)
    left = min(min_idx, max_idx)
    right = max(min_idx, max_idx)

    # Суммируем отрицательные элементы внутри интервала (не включая границы)
    total = 0
    for i in range(left + 1, right):
        if arr[i] < 0:
            total += arr[i]
    return total

def main():
    N = int(input("Введите размер массива N: "))
    print("Введите элементы массива:")
    arr = [int(input()) for _ in range(N)]

    result = sum_negative_between_min_max(arr)
    print("Сумма отрицательных элементов между минимальным и максимальным равна", result)


main()