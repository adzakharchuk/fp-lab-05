"""Тести варіанта 5: рухоме середнє температур та лінивість."""

from collections.abc import Iterator

import pytest

from lab05.streams import (
    first_exceeding,
    first_hot_period,
    moving_average,
    running_max,
    sliding_window,
    take,
)

DATA = [10.0, 20.0, 30.0, 40.0, 10.0]


def test_moving_average() -> None:
    assert list(moving_average(DATA, 2)) == [15.0, 25.0, 35.0, 25.0]
    assert list(moving_average(DATA, 5)) == [22.0]


def test_moving_average_edge_cases() -> None:
    assert list(moving_average([], 3)) == []
    assert list(moving_average([1.0, 2.0], 3)) == []
    with pytest.raises(ValueError):
        moving_average(DATA, 0)


def test_first_exceeding() -> None:
    assert first_exceeding(DATA, 2, 20.0, 2) == [25.0, 35.0]
    assert first_exceeding(DATA, 2, 100.0, 3) == []
    assert first_exceeding(DATA, 2, 0.0, 0) == []


def test_first_hot_period() -> None:
    assert first_hot_period(DATA, 2, 20.0) == [25.0, 35.0, 25.0]
    assert first_hot_period(DATA, 2, 100.0) == []


def test_running_max() -> None:
    assert list(running_max(DATA)) == [10.0, 20.0, 30.0, 40.0, 40.0]


def counting_source(counter: list[int]) -> Iterator[float]:
    value = 0.0
    while True:
        counter.append(1)
        yield value
        value += 1.0


def test_laziness_take_consumes_only_requested() -> None:
    counter: list[int] = []
    assert take(4, counting_source(counter)) == [0.0, 1.0, 2.0, 3.0]
    assert len(counter) == 4


def test_laziness_of_windows_and_average() -> None:
    counter: list[int] = []
    windows = sliding_window(counting_source(counter), 3)
    next(windows)
    assert len(counter) == 3
    next(windows)
    assert len(counter) == 4
    counter.clear()
    averages = moving_average(counting_source(counter), 3)
    assert take(2, averages) == [1.0, 2.0]
    assert len(counter) == 4
