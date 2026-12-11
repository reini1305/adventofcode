import pytest
from typing import List
from aoc import day, get_input


def create_python_expressions(input: List[str]) -> List[str]:
    output = []
    for line in input:
        line = line[6:]
        if "if" in line:
            line += " else acc"
        output.append(line)
    return output


def run_sim(instructions: List[str], start: int) -> int:
    acc = start
    for line in instructions:
        acc = eval(line)
    return acc


def part1(input: List[str]) -> int:
    instructions = create_python_expressions(input)
    result = run_sim(instructions, 2026)
    print(f'Day {day()}, Part 1: {result}')
    return result


def part2(input: List[str]) -> int:
    result = 0
    instructions = create_python_expressions(input)
    for start in range(-10000, 10000):
        if run_sim(instructions, start) == 2026:
            result += 1
    print(f'Day {day()}, Part 2: {result}')
    return result


if __name__ == "__main__":
    input = get_input()
    part1(input)
    part2(input)


@pytest.fixture
def puzzle_input():
    return [
        'acc = acc + 48 if acc < 460',
        'acc = 1538 - acc',
        'acc = 2109 - acc if acc > 1055',
        'acc = acc + 513',
        'acc = acc + -8 if acc > 1554',
        'acc = 3937 - acc',
        'acc = 4773 - acc if acc > 2385',
        'acc = acc + 1 if acc > 2380',
        'acc = 4765 - acc if acc < 2382',
        'acc = acc + -1 if acc < 2384',
        'acc = 4769 - acc if acc < 2385',
        'acc = acc + -359',
    ]


def test_day11_part1(puzzle_input: List[str]):
    assert part1(puzzle_input) == 3545


def test_day11_part2(puzzle_input: List[str]):
    assert part2(puzzle_input) == 40
