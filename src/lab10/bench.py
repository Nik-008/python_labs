import timeit
from collections import deque
from pathlib import Path
from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def bench_queue(n):
    """Сравнивает время n удалений из начала для list и collections.deque."""
    lst = list(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)

    dq = deque(range(n))
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)

    return t_list, t_deque


def bench_prepend(n):
    """Сравнивает время n вставок в начало для list и односвязного списка."""
    lst = []
    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)

    state = [None]

    def do_ll_prepend():
        state[0] = ll_prepend(state[0], 1)

    t_ll = timeit.timeit(do_ll_prepend, number=n)

    return t_list, t_ll


def run_benchmarks():
    """Запускает замеры для n=10_000 и n=100_000, печатает таблицу и сохраняет CSV."""
    sizes = (10_000, 100_000)
    header = ("operation", "n", "list_sec", "fast_struct_sec", "speedup")
    rows = []

    print(f"{'Операция':<22} | {'n':<7} | {'list (с)':<10} | {'deque/ll (с)':<12} | {'Быстрее в'}")
    print("-" * 72)

    for n in sizes:
        t_list_q, t_deque = bench_queue(n)
        ratio_q = t_list_q / t_deque
        print(f"{'queue pop(0)/popleft':<22} | {n:<7} | {t_list_q:<10.5f} | {t_deque:<12.5f} | {ratio_q:.1f}x")
        rows.append((
            "queue_pop",
            n,
            f"{t_list_q:.6f}",
            f"{t_deque:.6f}",
            f"{ratio_q:.2f}x",
        ))

    for n in sizes:
        t_list_p, t_ll = bench_prepend(n)
        ratio_p = t_list_p / t_ll
        print(f"{'prepend insert(0)/ll':<22} | {n:<7} | {t_list_p:<10.5f} | {t_ll:<12.5f} | {ratio_p:.1f}x")
        rows.append((
            "prepend",
            n,
            f"{t_list_p:.6f}",
            f"{t_ll:.6f}",
            f"{ratio_p:.2f}x",
        ))

    out_path = Path("data/lab10/bench.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    write_csv(rows, out_path, header=header)
    print("\nРезультаты сохранены в:", out_path)


if __name__ == "__main__":
    run_benchmarks()