import pytest
from typing import Tuple
from aoc import day


def part1(puzzle_input: Tuple[str, int, int]) -> str:
    letters = puzzle_input[0]
    start = puzzle_input[1]
    length = puzzle_input[2]
    for step in range(start + length):
        letters += (letters[step:step + step + 1])[::-1]
        if len(letters) > start + length:
            break
    result = letters[start - 1:start + length - 1]
    print(f'Day {day()}, Part 1: {result}')
    return result


def part2(puzzle_input: Tuple[str, int, int]) -> str:
    result = ''
    return result


if __name__ == "__main__":
    input = ('cwnfmhvt', 1347, 16)
    part1(input)
    part2(input)


@pytest.fixture
def puzzle_input():
    return ('abcde', 60, 8)


def test_day8_part1(puzzle_input: Tuple[str, int, int]):
    assert part1(puzzle_input) == 'dceacbed'


def test_day8_part2(puzzle_input: Tuple[str, int, int]):
    assert part2(puzzle_input) == 'edebcaac'
