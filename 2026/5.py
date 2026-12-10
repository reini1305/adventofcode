import pytest
from typing import Callable, List, Set
from aoc import day


def get_reachable(
        start: str,
        operations: List[Callable[[str], str]]) -> Set[str]:
    reachable: Set[str] = set()
    reachable.add(start)
    for op in operations:
        reachable.add(op(start))
    return reachable


def get_reachable_limited(
        start: str,
        operations: List[Callable[[str], str]]) -> Set[str]:
    reachable: Set[str] = set()
    reachable.add(start)
    for op in operations:
        out = op(start)
        if len(out) > 4:
            continue
        reachable.add(out)
    return reachable


def part1(input: List[Callable[[str], str]]) -> int:
    reachable: Set[str] = set('0')
    for _ in range(3):
        new_reachable: Set[str] = set()
        for r in reachable:
            new_reachable |= get_reachable(r, input)
        reachable |= new_reachable
    result = sum(int(r) for r in reachable)
    print(f'Day {day()}, Part 1: {result}')
    return result


def part2(input: List[Callable[[str], str]]) -> int:
    reachable: Set[str] = set('0')
    for _ in range(20):
        new_reachable: Set[str] = set()
        for r in reachable:
            new_reachable |= get_reachable_limited(r, input)
        reachable |= new_reachable
    result = sum(int(r) for r in reachable)
    print(f'Day {day()}, Part 2: {result}')
    return result


if __name__ == "__main__":
    input = [
        lambda x: str(int(x + '6')),
        lambda x: str(int(x + '7')),
        lambda x: str(int(x) * 5),
        lambda x: str(int(x) * 6),
        lambda x: str(int(x) // 3),
        lambda x: x.replace('0', '9'),
        lambda x: x.replace('1', '9'),
        lambda x: oct(int(x))[2:],
        lambda x: x[:-1] if len(x) > 1 else '0'
    ]
    part1(input)
    part2(input)


@pytest.fixture
def puzzle_input():
    return [
        lambda x: str(int(x + '9')),
        lambda x: str(int(x) * 9),
        lambda x: str(int(x) // 2),
        lambda x: x.replace('1', '9'),
        lambda x: oct(int(x))[2:],
        lambda x: x[:-1] if len(x) > 1 else '0'
    ]


def test_day5_part1(puzzle_input: List[Callable[[str], str]]):
    assert part1(puzzle_input) == 4268


def test_day5_part2(puzzle_input: List[Callable[[str], str]]):
    assert part2(puzzle_input) == 35332647
