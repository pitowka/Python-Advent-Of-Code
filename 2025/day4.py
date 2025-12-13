from itertools import count
from typing import Dict, Any

from commons.inputs import Input

class Point:
    def __init__(self, co_x: int, co_y: int, paper: str) -> None:
        self.coordinates:tuple[int, int] = co_x, co_y
        self.paper = paper

    def neighbors(self) -> list[tuple[int, int]]:
        neighbors = []
        for xx in (self.coordinates[0] - 1, self.coordinates[0], self.coordinates[0] + 1):
            for yy in (self.coordinates[1] - 1, self.coordinates[1], self.coordinates[1] + 1):
                if xx != self.coordinates[0] or yy != self.coordinates[1]:
                    neighbors.append((xx, yy))

        return neighbors

    def coordinates(self) -> tuple[int, int]:
        return self.coordinates[0], self.coordinates[1]

    def __repr__(self):
        return f'{self.paper} at {self.coordinates}'

class Grid:
    def __init__(self, grid: Dict[tuple[int, int], Point]) -> None:
        self.grid:Dict[tuple[int, int], Point] = grid
        self.max_x = max(map(lambda x: x[0], self.grid.keys()))
        self.max_y = max(map(lambda x: x[1], self.grid.keys()))

    @staticmethod
    def from_list(str_grid: list[str]) -> "Grid":
        points = [Point(x, y, ch) for y, row in enumerate(str_grid) for x, ch in enumerate(row)]
        grid: Dict[tuple[int, int], Point] = {p.coordinates: p for p in points}

        return Grid(grid)


    def is_in_grid(self, coordinate: tuple[int, int]) -> bool:
        return 0 <= coordinate[0] <= self.max_x and 0 <= coordinate[1] <= self.max_y

    def papers(self, point: Point) -> list[Point]:
        return list(filter(lambda p: p in self.grid and self.grid[p].paper == '@',
                        filter(lambda p: self.is_in_grid(p), point.neighbors())))

    def remove_papers(self, points_to_remove:list[Point]) -> "Grid":
        to_remove = set(map(lambda pp: pp.coordinates, points_to_remove))

        new_grid: Dict[tuple[int, int], Point] = {}
        for co, p in self.grid.items():
            if co not in to_remove:
                new_grid[co] = p

        return Grid(new_grid)

    def reached_papers(self) -> list[Point]:
        return list(
            filter(lambda p: len(self.papers(p)) < 4,
                   filter(lambda p: p.paper == '@',
                          self.grid.values())))

    def part1(self) -> int:
            return len(self.reached_papers())

    def part2(self) -> int:
        total_reached = 0
        rp = self.reached_papers()
        actual_grid = self

        while len(rp) > 0:
            total_reached += len(rp)
            actual_grid = actual_grid.remove_papers(rp)
            rp = actual_grid.reached_papers()

        return total_reached

print(
    Grid.from_list(Input('inputs/day4').as_list()).part1()
)

print(
    Grid.from_list(Input('inputs/day4').as_list()).part2()
)
