from collections import deque
import heapq
from itertools import groupby

import pytest
from typing import List, Set, Tuple
from aoc import day, get_input


# returns list of (walls, list(robot, goal))
def get_grids(input: List[str]) -> List[
      Tuple[Set[complex], List[Tuple[complex, complex]]]]:
    grids: List[Tuple[Set[complex], List[Tuple[complex, complex]]]] = []

    sublists = [
        list(g) for k, g in groupby(input, key=lambda x: x == '') if not k]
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


def get_shortest_path(
        walls: Set[complex],
        robot: complex,
        goal: complex) -> List[complex]:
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


def get_fewest_instructions(
        walls: Set[complex],
        robot_goals: List[Tuple[complex, complex]]) -> int:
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


def get_fewest_simultaneous_instructions(
      grids: List[Tuple[Set[complex], List[Tuple[complex, complex]]]]) -> int:
    total = 1
    for walls, robot_shelters in grids:
        robots = [r[0] for r in robot_shelters]
        shelters = [s[1] for s in robot_shelters]
        # pre-calculate all distances to all shelters
        dist = dict.fromkeys(shelters, 0)
        queue = deque(shelters)
        while queue:
            node = queue.popleft()
            for dir in [1+0j, -1+0j, 1j, -1j]:
                curr = node + dir
                if curr not in walls and curr not in dist:
                    dist[curr] = dist[node] + 1
                    queue.append(curr)
        start = frozenset(robots)
        seen = {start: 0}
        heap = [(max(dist[p] for p in start), 0, start)]
        while heap:
            to_goal, from_start, state = heapq.heappop(heap)
            if to_goal == from_start:
                total *= from_start
                break
            if from_start > seen[state]:
                continue
            for dir in [1+0j, -1+0j, 1j, -1j]:
                nxt = frozenset(
                    node + dir if node + dir not in walls else node
                    for node in state)
                if seen.get(nxt, from_start + 2) > from_start + 1:
                    seen[nxt] = from_start + 1
                    h = max(dist[p] for p in nxt)
                    heapq.heappush(
                        heap,
                        (from_start + 1 + h, from_start + 1, nxt))
    return total


def part2(input: List[str]) -> int:
    grids = get_grids(input)
    result = get_fewest_simultaneous_instructions(grids)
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
    assert part2(puzzle_input) == 34 * 16 * 21
