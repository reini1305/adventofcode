from bisect import bisect_left
from functools import cache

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


def build_password_length_map(seed, start_pos, pass_length):
    target_length = int(start_pos + pass_length)
    total_length = len(seed)
    n = 1
    length_map = [total_length]
    
    while total_length < target_length:
        total_length += n
        length_map.append(total_length)
        n += 1

    return length_map


def get_password(seed, start_pos, pass_length, length_map):
    password = ""
    for i in range(pass_length):
        char_pos = start_pos + i
        while char_pos > len(seed):
            step = bisect_left(length_map, char_pos)
            char_pos = step + length_map[step] - char_pos
        password += seed[char_pos-1]

    return password


def part2(puzzle_input: Tuple[str, int, int]) -> str:
    seed, start, length = puzzle_input
    start += 10**14
    length_map = build_password_length_map(seed, start, length)
    result = get_password(seed, start, length, length_map)
    print(f'Day {day()}, Part 2: {result}')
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
