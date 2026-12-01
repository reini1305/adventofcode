from collections import defaultdict

import pytest
from typing import DefaultDict, Dict, List
from aoc import day, get_num_input


def inventory(input:List[int]) -> DefaultDict[int, int]:
    inv : DefaultDict[int, int] = defaultdict(int)
    for item in input:
        inv[item] += 1

    return inv

def part1(input: List[int]) -> int:
    inv = inventory(input)
    sorted_dict = {key: value for key, 
                   value in sorted(inv.items(), key=lambda item: item[1], reverse=True)}
    result = 1
    for i, item in enumerate(sorted_dict):
        result *= item
        if i == 2:
            break
    print(f'Day {day()}, Part 1: {result}')
    return result


def part2(input: List[int]) -> int:
    inv = inventory(input)
    sorted_dict = {key: value for key, 
                   value in sorted(inv.items(), key=lambda item: item[1])}
    result = 1
    for i, item in enumerate(sorted_dict):
        result *= item
        if i == 2:
            break
    print(f'Day {day()}, Part 2: {result}')
    return result


if __name__ == "__main__":
    input = get_num_input()
    part1(input)
    part2(input)


@pytest.fixture
def puzzle_input():
    return [
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    ]


def test_day1_part1(puzzle_input: List[int]):
    assert part1(puzzle_input) == 186276


def test_day1_part2(puzzle_input: List[int]):
    assert part2(puzzle_input) == 193050
