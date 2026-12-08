from collections import defaultdict

import pytest
from typing import DefaultDict, Dict, List
from aoc import day, get_input


def get_nodes(input: List[str]) -> Dict[int, List[int]]:
    nodes: Dict[int, List[int]] = {}

    return nodes


def get_min_length(start: int, end: int, nodes: Dict[int, List[int]]) -> int:

    return 0


def part1(input: List[str]) -> int:
    nodes = get_nodes(input)
    distances: DefaultDict[int, int] = defaultdict(int)
    for start in nodes:
        for end in nodes:
            distances[start] += get_min_length(start, end, nodes)
    result = max(distances[d] for d in distances)
    print(f'Day {day()}, Part 1: {result}')
    return result


def part2(input: List[str]) -> int:
    result = 0
    print(f'Day {day()}, Part 2: {result}')
    return result


if __name__ == "__main__":
    input = get_input()
    part1(input)
    part2(input)


@pytest.fixture
def puzzle_input():
    return [
        '7-8',
        '6-9,8',
        '1-4,6',
        '5-7,6,2',
        '9-2,4',
        '3-1',
        '8-3',
    ]


def test_day6_part1(puzzle_input: List[str]):
    assert part1(puzzle_input) == 0


def test_day6_part2(puzzle_input: List[str]):
    assert part2(puzzle_input) == 0
