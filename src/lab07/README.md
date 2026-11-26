# ЛР7 — Поиск, сортировка и измерение времени

### Цель: реализовать базовые алгоритмы поиска и сортировки своими руками, измерить их на разных объёмах данных и увидеть, как число шагов превращается в секунды. Научиться проверять свою функцию сравнением с эталоном.

---

# Задание A. Поиск (search.py)

## linear_search
```py
def linear_search(nums, x):
    """Индекс первого вхождения x или -1."""
    for i in range(len(nums)):
        if nums[i] == x:
            return i
    return -1
```

## binary_search
```py
def binary_search(sorted_nums, x):
    """
    Индекс x в отсортированном по возрастанию списке или -1.
    На неотсортированном списке результат не определён.
    """
    lo = 0
    hi = len(sorted_nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_nums[mid] == x:
            return mid
        elif sorted_nums[mid] > x:
            hi = mid - 1
        else:
            lo = mid + 1
    return -1
```

## two_sum_brute
```py
def two_sum_brute(nums, target):
    """Пара индексов (i, j), i < j, nums[i] + nums[j] == target, или None."""
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None
```

## two_sum_fast
```py
def two_sum_fast(nums, target):
    """То же, что two_sum_brute, но за один проход со словарём."""
    seen = {}
    for i in range(len(nums)):
        x = nums[i]
        need = target - x
        if need in seen:
            return (seen[need], i)
        seen[x] = i
    return None
```

# Задание B. Сортировки (sorting.py)

## bubble_sort
```py
def bubble_sort(nums):
    """Новый список, отсортированный по возрастанию. Исходный не меняется."""
    a = list(nums)
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a
```

## insertion_sort
```py
def insertion_sort(nums):
    """Тот же контракт, что у bubble_sort."""
    a = list(nums)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a
```

## selection_sort
```py
def selection_sort(nums):
    """Тот же контракт, что у bubble_sort."""
    a = list(nums)
    n = len(a)
    for i in range(n - 1):
        mn = i
        for j in range(i + 1, n):
            if a[j] < a[mn]:
                mn = j
        a[i], a[mn] = a[mn], a[i]
    return a
```

# Задание C. Проверка против эталона (check.py)
```py
import random
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort


def check_sorting(fn, trials=100):
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        original = list(nums)
        result = fn(nums)
        assert result == sorted(nums), f"{fn.__name__} ошиблась на {nums}: {result}"
        assert nums == original, f"{fn.__name__} изменила исходный список"
    return trials


def check_search(trials=100):
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-50, 50) for _ in range(n)]
        x = random.randint(-60, 60)

        try:
            expected_lin = nums.index(x)
        except ValueError:
            expected_lin = -1
        actual_lin = linear_search(nums, x)
        assert actual_lin == expected_lin, f"linear_search ошиблась для {x} в {nums}"

        sorted_nums = sorted(nums)
        try:
            expected_bin = sorted_nums.index(x)
        except ValueError:
            expected_bin = -1
        actual_bin = binary_search(sorted_nums, x)
        if expected_bin == -1:
            assert actual_bin == -1, f"binary_search нашла несуществующий {x}"
        else:
            assert actual_bin != -1 and sorted_nums[actual_bin] == x, f"binary_search ошиблась для {x}"
    return trials


def check_two_sum(trials=100):
    for _ in range(trials):
        n = random.randint(0, 30)
        nums = [random.randint(-30, 30) for _ in range(n)]
        target = random.randint(-60, 60)
        a = two_sum_brute(nums, target)
        b = two_sum_fast(nums, target)
        if a is None:
            assert b is None, f"brute не нашёл, fast нашёл {b}"
            continue
        assert b is not None, f"brute нашёл {a}, fast не нашёл"
        i, j = a
        assert nums[i] + nums[j] == target, f"brute вернул неверные индексы {a}"
        i, j = b
        assert nums[i] + nums[j] == target, f"fast вернул неверные индексы {b}"
    return trials


def main():
    random.seed(42)
    total = 0
    for fn in (bubble_sort, insertion_sort, selection_sort):
        total += check_sorting(fn)
    total += check_search()
    total += check_two_sum()
    print(f"OK: {total} проверок")


if __name__ == "__main__":
    main()
```
![](../../images/lab07/check.png)

# Задание D. Бенчмарк (bench.py)
```py
import os
import random
import timeit

from src.lab04.io_txt_csv import write_csv
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast

OUT_PATH = "data/lab07/bench.csv"


def make_numbers(n):
    """Создаёт список из n случайных чисел."""
    return [random.randint(-1_000_000, 1_000_000) for _ in range(n)]


def measure(fn, number=1, repeat=3):
    """Измеряет минимальное время выполнения функции по повторам."""
    times = timeit.repeat(fn, number=number, repeat=repeat)
    return min(times) / number


def bench_sorts():
    """Сравнивает три сортировки со sorted."""
    rows = []
    algorithms = [
        ("sorted", sorted),
        ("bubble_sort", bubble_sort),
        ("insertion_sort", insertion_sort),
        ("selection_sort", selection_sort),
    ]
    for n in (1_000, 10_000, 100_000):
        data = make_numbers(n)
        for name, fn in algorithms:
            if n > 10_000 and name != "sorted":
                seconds = "> 60 с (не запускалось)"
            else:
                seconds = f"{measure(lambda: fn(data)):.6f}"
            rows.append(("sort", n, name, seconds))
    return rows


def bench_search():
    """Сравнивает линейный и бинарный поиск."""
    data = make_numbers(100_000)
    queries = [random.choice(data) for _ in range(10_000)]
    rows = []

    def run_linear():
        for x in queries:
            linear_search(data, x)

    linear_time = measure(run_linear, repeat=1)
    rows.append(("search", 100_000, "linear_search", f"{linear_time:.6f}"))

    sort_time = measure(lambda: sorted(data), number=10)
    sorted_data = sorted(data)
    rows.append(("search", 100_000, "sort_before_binary", f"{sort_time:.6f}"))

    def run_binary():
        for x in queries:
            binary_search(sorted_data, x)

    binary_time = measure(run_binary)
    rows.append(("search", 100_000, "binary_search", f"{binary_time:.6f}"))
    rows.append(("search", 100_000, "binary+sort", f"{sort_time + binary_time:.6f}"))
    return rows


def bench_two_sum():
    """Сравнивает два решения задачи Two Sum."""
    rows = []
    for n in (1_000, 10_000):
        nums = [random.randint(0, 10**12) for _ in range(n)]
        target = nums[-2] + nums[-1]

        brute_time = measure(lambda: two_sum_brute(nums, target), repeat=1)
        rows.append(("two_sum", n, "two_sum_brute", f"{brute_time:.6f}"))

        fast_time = measure(lambda: two_sum_fast(nums, target), number=100)
        rows.append(("two_sum", n, "two_sum_fast", f"{fast_time:.6f}"))
    return rows


def print_table(rows):
    """Выводит результаты в виде таблицы."""
    print(f"{'task':<10} | {'n':>8} | {'impl':<22} | {'seconds':>25}")
    print("-" * 75)
    last = None
    for task, n, impl, seconds in rows:
        if last is not None and (task, n) != last:
            print()
        print(f"{task:<10} | {n:>8} | {impl:<22} | {seconds:>25}")
        last = (task, n)


def main():
    random.seed(42)
    rows = []
    rows += bench_sorts()
    rows += bench_search()
    rows += bench_two_sum()

    print("\nРЕЗУЛЬТАТЫ БЕНЧМАРКА")
    print_table(rows)

    os.makedirs("data/lab07", exist_ok=True)
    write_csv(rows, OUT_PATH, header=("task", "n", "impl", "seconds"))
    print(f"\nРезультаты сохранены в {OUT_PATH}")


if __name__ == "__main__":
    main()
```
![](../../images/lab07/bench.png)