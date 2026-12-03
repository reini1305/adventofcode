import pytest
from typing import List, Set, Tuple
from aoc import day, get_input


def get_squares(x: int, y: int, input: List[str]) -> Set[Tuple[int, int, int]]:
    squares: Set[Tuple[int, int, int]] = set()
    max_size = len(input[0]) - max(x, y)
    if input[y][x] == ".":
        return squares
    for size in range(1, max_size):
        if (
            input[y][x + size] == "#"
            and input[y + size][x + size] == "#"
            and input[y + size][x] == "#"
        ):
            squares.add((x, y, size))
    return squares


def part1(input: List[str]) -> int:
    result = 0
    for x in range(len(input[0]) - 1):
        for y in range(len(input) - 1):
            result += len(get_squares(x, y, input))
    print(f"Day {day()}, Part 1: {result}")
    return result


def get_rotated_squares(x: int, y: int, input: List[str]) -> int:
    squares = 0
    max_size = len(input[0]) - min(x, y)
    if input[y][x] == ".":
        return squares
    for offset_x in range(1, max_size):
        for offset_y in range(max_size):
            try:
                if (
                    (x - offset_y) >= 0
                    and input[y + offset_y][x + offset_x] == "#"
                    and input[y + offset_y + offset_x][x + offset_x - offset_y] == "#"
                    and input[y + offset_x][x - offset_y] == "#"
                ):
                    squares += 1
            except IndexError:
                pass
    return squares


def part2(input: List[str]) -> int:
    result = 0
    for x in range(len(input[0]) - 1):
        for y in range(len(input) - 1):
            result += get_rotated_squares(x, y, input)
    print(f"Day {day()}, Part 2: {result}")
    return result


if __name__ == "__main__":
    input = get_input()
    part1(input)
    part2(input)


@pytest.fixture
def puzzle_input():
    return True


def test_day3_part1(puzzle_input: List[str]):
    puzzle_input = [
        "#####",
        "#####",
        "#####",
        "#####",
        "#####",
    ]
    assert part1(puzzle_input) == 30


def test_day3_part2(puzzle_input: List[str]):
    puzzle_input = [
        ".#...",
        "....#",
        ".....",
        "#....",
        "...#.",
    ]
    assert part2(puzzle_input) == 1
    puzzle_input = [
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
    ]
    assert part2(puzzle_input) == 196
