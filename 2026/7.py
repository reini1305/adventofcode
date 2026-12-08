from functools import cache

import pytest
from typing import Dict, List

from sympy import Eq, linear_eq_to_matrix, linsolve, symbols
from aoc import day, get_input


INSTRUCTIONS: Dict[str, str] = {}


def get_instructions(input: List[str]) -> Dict[str, str]:
    instructions = {}
    for line in input:
        src, inst = line.split(' is ')
        instructions[src] = inst
    return instructions


@cache
def where_is(node: str) -> complex:
    pos = 0 + 0j
    i = INSTRUCTIONS[node]
    if i.startswith('at'):
        x, y = i[3:].split(',')
        return complex(int(x), int(y))
    elif i.startswith('between'):
        a, b = i[8:].split(' and ')
        return (where_is(a) + where_is(b)) / 2
    else:
        offset, origin = i.split(' from ')
        x, y = offset.split(',')
        return complex(int(x), int(y)) + where_is(origin)
    return pos


def part1(input: List[str]) -> complex:
    global INSTRUCTIONS
    INSTRUCTIONS = get_instructions(input)
    result = where_is('SHOVEL')
    print(f'Day {day()}, Part 1: {result}')
    return result


def parse_equations(input: List[str]):
    """One pass: build sympy symbols and x/y equation lists."""
    syms = {}
    eqs_x, eqs_y = [], []

    def sym(name):
        if name not in syms:
            syms[name] = symbols(name)
        return syms[name]

    for line in input:
        if " is at " in line:
            name, rest = line.split(" is at ")
            x, y = map(int, rest.split(","))
            eqs_x.append(Eq(sym(name), x))
            eqs_y.append(Eq(sym(name), y))
        elif " is between " in line:
            name, rest = line.split(" is between ")
            a, b = rest.split(" and ")
            eqs_x.append(Eq(2 * sym(name), sym(a) + sym(b)))
            eqs_y.append(Eq(2 * sym(name), sym(a) + sym(b)))
        else:
            name, rest = line.split(" is ")
            diffs_str, src = rest.split(" from ")
            dx, dy = map(int, diffs_str.split(","))
            eqs_x.append(Eq(sym(name), sym(src) + dx))
            eqs_y.append(Eq(sym(name), sym(src) + dy))

    return syms, eqs_x, eqs_y


def part2(input: List[str]) -> complex:
    syms, eqs_x, eqs_y = parse_equations(input)
    names = sorted(syms)
    variables = [syms[name] for name in names]
    target = names.index("X")

    def solve(eqs):
        A, b = linear_eq_to_matrix(eqs, variables)
        return next(iter(linsolve((A, b), variables)))[target]

    result = complex(solve(eqs_x), solve(eqs_y))
    print(f'Day {day()}, Part 2: {result}')
    return result


if __name__ == "__main__":
    input = get_input()
    part1(input)
    part2(input)


@pytest.fixture
def puzzle_input():
    return [
        'A is at 10606,13707',
        'B is +17,-161 from A',
        'C is -91,+60 from D',
        'E is at 10379,13888',
        'G is +0,-0 from H',
        'SHOVEL is between F and C',
        'F is at 9960,13817',
        'D is between E and B',
    ]


def test_day7_part1(puzzle_input: List[str]):
    assert part1(puzzle_input) == 10185 + 13797j
