from itertools import count
from typing import Dict

from commons.inputs import Input

class Point:
    def __init__(self, co_x: int, co_y: int, paper: str) -> None:
        self.coordinates = (co_x, co_y)
        self.paper = paper

    def neighbors(self) -> list[tuple[int, int]]:
        neighbors = []
        for xx in (self.coordinates[0] - 1, self.coordinates[0], self.coordinates[0] + 1):
            for yy in (self.coordinates[1] - 1, self.coordinates[1], self.coordinates[1] + 1):
                if xx != self.coordinates[0] or yy != self.coordinates[1]:
                    neighbors.append((xx, yy))

        return neighbors

    def __repr__(self):
        return f'{self.paper} at {self.coordinates}'

class Grid:
    def __init__(self, grid: list[str]) -> None:
        points = [Point(x, y, ch) for y, row in enumerate(grid) for x, ch in enumerate(row)]
        self.grid:Dict[tuple[int, int], Point] = {p.coordinates: p for p in points}
        self.max_x = max(map(lambda x: x[0], self.grid.keys()))
        self.max_y = max(map(lambda x: x[1], self.grid.keys()))

    def is_in_grid(self, coordinate: tuple[int, int]) -> bool:
        return 0 <= coordinate[0] <= self.max_x and 0 <= coordinate[1] <= self.max_y

    def number_of_papers(self, point: Point) -> int:
        return len(
            list(filter(lambda p: p in self.grid and self.grid[p].paper == '@',
                        filter(lambda p: self.is_in_grid(p), point.neighbors()))))

    def part1(self) -> int:
            return len(
                list(
                    filter(lambda p: self.number_of_papers(p) < 4,
                       filter(lambda p: p.paper == '@',
                              self.grid.values()))))

print(
    Grid(Input('inputs/day4').as_list()).part1()
)
