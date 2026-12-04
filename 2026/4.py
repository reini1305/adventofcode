import pytest
from typing import Dict, List
from aoc import day, get_input


def get_min_length(input: str) -> int:
    for buffer_length in range(1, len(input) + 1):
        buffer: Dict[int, str] = {i: '?' for i in range(buffer_length)}
        works = True
        for i, c in enumerate(input):
            idx = i % buffer_length
            if c == '?':
                continue
            if buffer[idx] != '?' and buffer[idx] != c:
                works = False
                break
            else:
                buffer[idx] = c
        if works:
            return buffer_length
    return 0


def part1(input: List[str]) -> int:
    result = 0
    for line in input:
        result += get_min_length(line)
    print(f'Day {day()}, Part 1: {result}')
    return result


def part2(input: List[str]) -> int:
    result = get_min_length(''.join(input))
    print(f'Day {day()}, Part 2: {result}')
    return result


if __name__ == "__main__":
    input = get_input()
    part1(input)
    part2(input)


@pytest.fixture
def puzzle_input():
    return [
        'rgbrgbrgbr',
        '?rv',
        'o??v???y',
        '??bg?v??',
        '??b?????',
        '???',
    ]


def test_day4_part1(puzzle_input: List[str]):
    assert part1(puzzle_input) == 16


def test_day4_part2(puzzle_input: List[str]):
    puzzle_input = [
        'rro??',
        '?g',
        '?g???',
        '??r?????',
        '??g?',
        '??',
        'yy?v?o',
        '???v',
        'b?g??',
        '?y??v?or',
        '????r?o',
        '??',
        '?????',
        '?r??v?r',
    ]
    assert part2(puzzle_input) == 16
