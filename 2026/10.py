from itertools import groupby

import pytest
from typing import List, Set, Tuple
from aoc import day, get_input


# returns list of (walls, list(robot, goal))
def get_grids(input: List[str]) -> List[Tuple[Set[complex], List[Tuple[complex, complex]]]]:
    grids: List[Tuple[Set[complex], List[Tuple[complex, complex]]]] = []

    sublists = [list(g) for k, g in groupby(input, key=lambda x: x == '') if not k]
    for cur_grid in sublists:
        walls: Set[complex] = set()
        robots: List[complex] = []
        goals: List[complex] = []
        for y, line in enumerate(cur_grid):
            for x, c in enumerate(line):
                coord = complex(x, y)
                if c == '#':
                    walls.add(coord)
                elif c == '@':
                    robots.append(coord)
                elif c == 'S':
                    goals.append(coord)
        grids.append((walls, [(r, g) for r, g in zip(robots, goals)]))
    return grids


def get_shortest_path(walls: Set[complex], robot: complex, goal: complex) -> List[complex]:
    queue = [[robot]]
    visited = set()
    while queue:
        path = queue.pop()
        node = path[-1]
        visited.add(node)
        if node == goal:
            return path
        for dir in [1+0j, -1+0j, 1j, -1j]:
            curr = node + dir
            if curr not in walls and curr not in visited:
                new_path = list(path)
                new_path.append(curr)
                queue.append(new_path)
    return []


def get_fewest_instructions(walls: Set[complex], robot_goals: List[Tuple[complex, complex]]) -> int:
    num_instructions = 0
    for robot, goal in robot_goals:
        path = get_shortest_path(walls, robot, goal)
        num_instructions += len(path) - 1
    return num_instructions


def part1(input: List[str]) -> int:
    result = 1
    grids = get_grids(input)
    for grid in grids:
        result *= get_fewest_instructions(*grid)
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
        '###################',
        '#@#...#@....#@....#',
        '#.#.#.#.###.#.#####',
        '#...#.#.#.#.#.#...#',
        '#.#####.#.#.#.#.#.#',
        '#....S#...#S#...#S#',
        '###################',
        '',
        '#########################',
        '#@..#.#@....#@..#.#@....#',
        '#.###.#.#####.#.#.#####.#',
        '#.....#.#...#.#.#.#.#...#',
        '#####.#.#.###.###.#.#.###',
        '#....S#....S#....S#....S#',
        '#########################',
        '',
        '#########################',
        '#@..#...#@....#.#@......#',
        '#.#.#.#.#.#####.#.#.#####',
        '#.#...#.#.#.....#.#.....#',
        '#.#######.#.###.#.#####.#',
        '#...#...#.#...#.#.#...#.#',
        '#.#.#.###.###.#.#.###.#.#',
        '#.#....S#.....#S#...#..S#',
        '#########################',
    ]


def test_day10_part1(puzzle_input: List[str]):
    assert part1(puzzle_input) == 48384


def test_day10_part2(puzzle_input: List[str]):
    assert part2(puzzle_input) == 0
