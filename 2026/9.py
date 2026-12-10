import pytest
from typing import List, Tuple
from aoc import day, get_input


def pad_grid(input: List[str]) -> List[List[str]]:
    grid: List[List[str]] = []
    pad_line = ['#'] * (len(input[0]) + 2)
    grid.insert(0, pad_line)
    for line in input:
        grid.append(['#'] + list(line) + ['#'])
    grid.append(pad_line)
    return grid


def fill_grid(grid: List[List[str]]) -> Tuple[List[List[str]], bool]:
    changes = False
    dirs = [1 + 0j, -1 + 0j, 0 + 1j, 0 - 1j]  # right, left, down, up
    connects_from = {
        dirs[0]: 'FL-.',
        dirs[1]: '7J-.',
        dirs[2]: 'F7|.',
        dirs[3]: 'JL|.',
    }
    connects_to = {
        dirs[1]: 'FL-',
        dirs[0]: '7J-',
        dirs[3]: 'F7|',
        dirs[2]: 'JL|',
    }
    connects_to_extended = {
        dirs[1]: 'FL-.',
        dirs[0]: '7J-.',
        dirs[3]: 'F7|.',
        dirs[2]: 'JL|.',
    }
    for x in range(len(grid[0])):
        for y in range(len(grid)):
            if grid[y][x] != '.':
                continue
            loc = complex(x, y)
            attaches_to: List[complex] = []
            attaches_to_extended: List[complex] = []
            for d in dirs:
                new_loc = loc + d
                if grid[int(new_loc.imag)][int(new_loc.real)] in \
                   connects_to[d]:
                    attaches_to.append(d)
                if grid[int(new_loc.imag)][int(new_loc.real)] in\
                   connects_to_extended[d]:
                    attaches_to_extended.append(d)

            all_chars = set('FL7J-|.')
            for a in attaches_to:
                all_chars &= set(connects_from[a])
            all_chars -= set('.')
            all_chars_extended = set('FL7J-|.')
            for a in attaches_to_extended:
                all_chars_extended &= set(connects_from[a])
            all_chars_extended -= set('.')
            if len(all_chars) == 1:
                grid[y][x] = all_chars.pop()
                changes = True
            elif len(all_chars_extended) == 1:
                grid[y][x] = all_chars_extended.pop()
                changes = True
    return grid, changes


def score_grid(input: List[List[str]]) -> int:
    scores = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        '.': 0,
        '#': 0,
    }
    score = 0
    for x in range(len(input[0])):
        for y in range(len(input)):
            score += scores[input[y][x]] * (1 + (y-1) + 1000 * (x-1))
    return score


def part1(input: List[str]) -> int:
    grid = pad_grid(input)
    could_be_filled = True
    while could_be_filled:
        grid, could_be_filled = fill_grid(grid)
    result = score_grid(grid)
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
        '...#..',
        '......',
        'F...F.',
        'L..7..',
        '......',
        '...#..',
    ]


def test_day9_part1(puzzle_input: List[str]):
    assert part1(puzzle_input) == 290521


def test_day9_part2(puzzle_input: List[str]):
    assert part2(puzzle_input) == 0
