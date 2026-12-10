import pytest
from typing import List
import networkx as nx
from aoc import day, get_input


def get_nodes(input: List[str]) -> nx.Graph:
    nodes: nx.Graph = nx.Graph()
    for line in input:
        src, dst = line.split('-')
        nodes.add_edges_from((src, d) for d in dst.split(','))
    return nodes


def part1(input: List[str], max_depth=20) -> str:
    nodes = get_nodes(input)
    corners = [n for n in nodes.nodes if len(list(nodes.neighbors(n))) == 2]
    visited = {corners[0]}

    def walk(a, b, depth):
        visited.update([a, b])
        an = set(nodes.neighbors(a))
        bn = set(nodes.neighbors(b))
        c = (an.intersection(bn) - visited).pop()
        if depth == max_depth:
            return c
        visited.add(c)
        ca, cb = tuple(set(nodes.neighbors(c)) - visited)
        return walk(ca, cb, depth + 1)

    a, b = tuple(nodes.neighbors(corners[0]))
    result = walk(a, b, 1)
    print(f'Day {day()}, Part 1: {result}')
    return result


def part2(input: List[str]) -> str:
    nodes = get_nodes(input)
    known = {'1': 47 + 30j, '2': 29 + 59j, '3': 56 + 35j}
    result = ''

    def gen_candidates(p, distance):
        candidates = set()
        for d1 in range(distance + 1):
            d2 = distance - d1
            delta = d1 + d2 * 1j
            candidates.update((
                p + delta,
                p - delta,
                p + delta * 1j,
                p - delta * 1j,
                p + delta.conjugate(),
                p - delta.conjugate(),
                p + delta.conjugate() * 1j,
                p - delta.conjugate() * 1j,
            ))
        return candidates

    def unique_coord(u):
        candidates = gen_candidates(
            known['1'],
            nx.shortest_path_length(nodes, '1', u))
        for k, coord in known.items():
            candidates &= gen_candidates(
                coord,
                nx.shortest_path_length(nodes, k, u))
            if len(candidates) == 1:
                return candidates.pop()
        return None

    for n in set(nodes.nodes()) - set(known.keys()):
        coord = unique_coord(n)
        if coord:
            known[n] = coord
            coord_2026 = unique_coord('2026')
            if coord_2026:
                result = f"{int(coord_2026.real)},{int(coord_2026.imag)}"
                break
    print(f'Day {day()}, Part 2: {result}')
    return result


if __name__ == "__main__":
    input = get_input()
    part1(input)
    part2(input)


@pytest.fixture
def puzzle_input():
    return [
        '7-8',
        '6-9,8',
        '1-4,6',
        '5-7,6,2',
        '9-2,4',
        '3-1',
        '8-3',
    ]


def test_day6_part1(puzzle_input: List[str]):
    assert part1(puzzle_input, 1) == '6'


def test_day6_part2(puzzle_input: List[str]):
    assert part2(puzzle_input) == ''
