import math

import pytest
from typing import List, Tuple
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


def find_stride(idx, strides):
    left = 1
    right = len(strides) - 1
    res = None
    while True:
        if right - left <= 1:
            res = left
            break
        middle = (left + right) // 2

        if strides[middle] == idx:
            res = middle
            break
        elif strides[middle] < idx:
            left = middle
        else:
            right = middle
    if strides[res] < idx:
        return res + 1

    return res


def char_at(seed, pos, strides):
    if pos < len(seed):
        return seed[pos]
    post_seed_idx = pos - len(seed)
    cur_stride = find_stride(post_seed_idx, strides)
    if cur_stride == 1:
        return seed[0]
    in_stride_idx = (post_seed_idx - (strides[cur_stride - 1])) - 1
    original_idx = cur_stride - in_stride_idx - 1
    return char_at(seed, cur_stride - 1 + original_idx, strides)


def part2(puzzle_input: Tuple[str, int, int]) -> str:
    seed, start, length = puzzle_input
    start += 10000000000000
    result = ''
    # calculate necessary step
    num_chars = 0
    i = 1
    strides: List[int] = [None]
    while num_chars < start + length:
        num_chars = i * (i + 1) // 2
        strides.append(num_chars - 1)
        i += 1
    for i in range(start-1, start+length-1):
        result += char_at(seed, i, strides)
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
