from collections import defaultdict

import pytest
from typing import DefaultDict, Dict, List
from aoc import day, get_input


def jump(position: int, instruction: str) -> int:
    colors: Dict[str, int] = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    cur_pos = position % 6
    next_pos = colors[instruction]
    jump = next_pos - cur_pos
    if jump <= 0:
        jump += 6
    return position + jump


def part1(input: str) -> int:
    result = 0
    for instruction in input:
        result = jump(result, instruction)
    print(f'Day {day()}, Part 1: {result}')
    return result


def inventory(input: str) -> Dict[str, int]:
    inv: DefaultDict[str, int] = defaultdict(int)
    for item in input:
        inv[item] += 1
    return inv


def part2(input: str) -> int:
    result = 0
    instructions = inventory(input)
    for instruction in 'rvbgyo':
        if instruction in instructions:
            for _ in range(instructions[instruction]):
                result = jump(result, instruction)
    print(f'Day {day()}, Part 2: {result}')
    return result


if __name__ == "__main__":
    input = get_input()[0]
    part1(input)
    part2(input)


@pytest.fixture
def puzzle_input():
    return [
        'obbvb',
        'roygbv',
        'vbgyor',
        'vvvvvv',
        'rybryb',
        'vrvbvg',
        'groovyyoyo',
        'roygbvroygbvroygbv'
    ]


def test_day2_part1(puzzle_input: List[str]):
    assert part1(puzzle_input[0]) == 16
    assert part1(puzzle_input[1]) == 11
    assert part1(puzzle_input[2]) == 30
    assert part1(puzzle_input[3]) == 35


def test_day2_part2(puzzle_input: List[str]):
    assert part2(puzzle_input[4]) == 32
    assert part2(puzzle_input[5]) == 33
    assert part2(puzzle_input[6]) == 55
    assert part2(puzzle_input[7]) == 103
