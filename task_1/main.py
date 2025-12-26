import timeit
import random


# Алгоритм сортування вставками (Insertion Sort)
def insertion_sort(arr):
    """Сортування вставками - O(n²) в гіршому випадку"""
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# Алгоритм сортування злиттям (Merge Sort)
def merge_sort(arr):
    """Сортування злиттям - O(n log n) завжди"""
    if len(arr) <= 1:
        return arr.copy()

    arr = arr.copy()
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    """Злиття двох відсортованих масивів"""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


# Timsort (вбудований алгоритм Python)
def timsort(arr):
    """Timsort - вбудоване сортування Python"""
    return sorted(arr)


# Функція для генерації різних типів даних
def generate_data(size, data_type="random"):
    """Генерує масиви різних типів"""
    if data_type == "random":
        return [random.randint(0, 10000) for _ in range(size)]
    elif data_type == "sorted":
        return list(range(size))
    elif data_type == "reversed":
        return list(range(size, 0, -1))
    elif data_type == "partially_sorted":
        arr = list(range(size))
        for _ in range(size // 10):
            i, j = random.randint(0, size-1), random.randint(0, size-1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr


# Функція для вимірювання часу виконання
def measure_time(sort_func, data, number=10):
    """Вимірює час виконання алгоритму сортування"""
    timer = timeit.Timer(lambda: sort_func(data))
    time = timer.timeit(number=number)
    return time / number


# Основна функція тестування
def run_comparison():
    """Порівнює алгоритми на різних наборах даних"""

    sizes = [100, 500, 1000, 2000, 5000]
    data_types = ["random", "sorted", "reversed", "partially_sorted"]
    results = {
        "insertion_sort": {},
        "merge_sort": {},
        "timsort": {}
    }

    print("=" * 80)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ СОРТУВАННЯ")
    print("=" * 80)

    for data_type in data_types:
        print(f"\nТип даних: {data_type.upper()}")
        print("-" * 80)
        print(f"{'Розмір':<10} {'Insertion Sort':<20}" +
              f"{'Merge Sort':<20} {'Timsort':<20}")
        print("-" * 80)

        for algo in results:
            results[algo][data_type] = []

        for size in sizes:
            data = generate_data(size, data_type)

            # Для великих масивів пропускаємо insertion sort
            if size <= 2000:
                time_insertion = measure_time(insertion_sort, data, number=10)
                results["insertion_sort"][data_type].append(time_insertion)
                time_insertion_str = f"{time_insertion*1000:.4f} ms"
            else:
                results["insertion_sort"][data_type].append(None)
                time_insertion_str = "skipped"

            time_merge = measure_time(merge_sort, data, number=10)
            time_timsort = measure_time(timsort, data, number=10)

            results["merge_sort"][data_type].append(time_merge)
            results["timsort"][data_type].append(time_timsort)

            print(f"{size:<10} {time_insertion_str:<20} {time_merge*1000:.4f}"
                  + f" ms{'':<8} {time_timsort*1000:.4f} ms")

    print("\n" + "=" * 80)
    return results, sizes


if __name__ == "__main__":
    results, sizes = run_comparison()
