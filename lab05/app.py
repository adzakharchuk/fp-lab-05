"""Демонстрація лінивих потоків."""

from itertools import islice, starmap

from lab05.streams import (
    drop,
    fib_stream,
    first_exceeding,
    first_hot_period,
    moving_average,
    naturals,
    running_max,
    sliding_window,
    take,
)

TEMPERATURES = [18.0, 19.5, 21.0, 24.5, 26.0, 25.0, 22.0, 20.5, 27.5, 28.0, 29.5]


def run() -> None:
    """Запуск демонстраційного сценарію."""
    print(f"Перші 10 Фібоначчі: {take(10, fib_stream())}")
    print(f"Пропустити 5, взяти 8: {take(8, drop(5, fib_stream()))}")
    sums = islice(starmap(lambda *w: sum(w), sliding_window(naturals(), 3)), 10)
    print(f"Перші 10 сум вікон по 3: {list(sums)}")
    print(f"\nТемператури: {TEMPERATURES}")
    averages = [round(a, 2) for a in moving_average(TEMPERATURES, 3)]
    print(f"Рухоме середнє (k=3): {averages}")
    exceeding = [round(a, 2) for a in first_exceeding(TEMPERATURES, 3, 24.0, 3)]
    print(f"Перші 3 середні > 24.0: {exceeding}")
    hot = [round(a, 2) for a in first_hot_period(TEMPERATURES, 3, 24.0)]
    print(f"Перший відрізок середніх > 24.0: {hot}")
    print(f"Префіксний максимум: {list(running_max(TEMPERATURES))}")
