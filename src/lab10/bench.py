import timeit
from collections import deque
from pathlib import Path

from src.lab10.linked_list import ll_prepend
from src.lab04.io_txt_csv import write_csv


def bench_queue(n: int) -> tuple[float, float]:
    lst = list(range(n))
    dq = deque(range(n))

    t_list = timeit.timeit(
        lambda: lst.pop(0),
        number=n
    )

    t_deque = timeit.timeit(
        lambda: dq.popleft(),
        number=n
    )

    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    lst = []
    head = None

    def list_prepend():
        lst.insert(0, 1)

    def linked_prepend():
        nonlocal head
        head = ll_prepend(head, 1)

    t_list = timeit.timeit(
        list_prepend,
        number=n
    )

    t_linked = timeit.timeit(
        linked_prepend,
        number=n
    )

    return t_list, t_linked


def main():
    sizes = [10_000, 100_000]
    rows = []

    print(
        f"{'Операция':<15}"
        f"{'N':>10}"
        f"{'list, с':>14}"
        f"{'deque/ll, с':>14}"
        f"{'Ускорение':>14}"
    )

    print("-" * 67)

    for n in sizes:
        t_list, t_deque = bench_queue(n)
        speedup = t_list / t_deque

        rows.append((
            "queue",
            n,
            t_list,
            t_deque,
            speedup
        ))

        print(
            f"{'queue':<15}"
            f"{n:>10}"
            f"{t_list:>14.6f}"
            f"{t_deque:>14.6f}"
            f"{speedup:>13.2f}x"
        )

    for n in sizes:
        t_list, t_linked = bench_prepend(n)
        speedup = t_list / t_linked

        rows.append((
            "prepend",
            n,
            t_list,
            t_linked,
            speedup
        ))

        print(
            f"{'prepend':<15}"
            f"{n:>10}"
            f"{t_list:>14.6f}"
            f"{t_linked:>14.6f}"
            f"{speedup:>13.2f}x"
        )

    path = Path("data/lab10/bench.csv")

    write_csv(
        rows,
        path,
        header=(
            "operation",
            "n",
            "list_time",
            "alternative_time",
            "speedup"
        )
    )

    print(f"\nРезультаты сохранены в {path}")


if __name__ == "__main__":
    main()