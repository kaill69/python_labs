from __future__ import annotations
from pathlib import Path
import random
import timeit

from src.lab04.io_txt_csv import write_csv
from src.lab07.search import binary_search, linear_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort


def bench_sorts():
    rows = []
    for n in (1_000, 10_000, 100_000):
        data = [random.randint(-100_000, 100_000) for _ in range(n)]
        for name, fn in (
            ("bubble_sort", bubble_sort),
            ("insertion_sort", insertion_sort),
            ("selection_sort", selection_sort),
        ):
            if n >= 100_000:
                rows.append(("sort", n, name, "> 60"))
            else:
                t = timeit.timeit(lambda f=fn, d=data: f(d), number=1)
                rows.append(("sort", n, name, f"{t:.6f}"))

        t = timeit.timeit(lambda d=data: sorted(d), number=1)
        rows.append(("sort", n, "sorted", f"{t:.6f}"))
    return rows


def bench_search():
    n = 100_000
    data = [random.randint(-100_000, 100_000) for _ in range(n)]
    sorted_data = sorted(data)
    queries = [random.randint(-120_000, 120_000) for _ in range(10_000)]

    def run_linear():
        for q in queries:
            linear_search(data, q)

    def run_binary():
        for q in queries:
            binary_search(sorted_data, q)

    def run_sort_and_binary():
        local_sorted = sorted(data)
        for q in queries:
            binary_search(local_sorted, q)

    t_lin = timeit.timeit(run_linear, number=1)
    t_bin = timeit.timeit(run_binary, number=1)
    t_both = timeit.timeit(run_sort_and_binary, number=1)

    return [
        ("search", n, "linear_search (10000 q)", f"{t_lin:.6f}"),
        ("search", n, "binary_search (10000 q)", f"{t_bin:.6f}"),
        ("search", n, "sorted + binary_search (10000 q)", f"{t_both:.6f}"),
    ]


def bench_two_sum():
    rows = []
    for n in (1_000, 10_000):
        data = random.sample(range(0, 10**12), n)
        target = data[-2] + data[-1]
        t_brute = timeit.timeit(lambda d=data, t=target: two_sum_brute(d, t), number=1)
        t_fast = timeit.timeit(lambda d=data, t=target: two_sum_fast(d, t), number=1)
        rows.append(("two_sum", n, "two_sum_brute", f"{t_brute:.6f}"))
        rows.append(("two_sum", n, "two_sum_fast", f"{t_fast:.6f}"))
    return rows


if __name__ == "__main__":
    random.seed(42)
    rows = bench_sorts() + bench_search() + bench_two_sum()

    print(f"{'task':<10} | {'n':>7} | {'impl':<32} | {'seconds':>10}")
    print("-" * 68)
    for task, n, impl, sec in rows:
        print(f"{task:<10} | {n:>7} | {impl:<32} | {sec:>10}")

    Path("data/lab07").mkdir(parents=True, exist_ok=True)
    write_csv(rows, "data/lab07/bench.csv", header=("task", "n", "impl", "seconds"))
