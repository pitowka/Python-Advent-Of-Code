from commons.inputs import Input

class Range:
    def __init__(self, r: str) -> None:
        self.low, self.high = [int(x) for x in r.split("-")]

    def is_in_range(self, x: int) -> bool:
        return self.low <= x <= self.high

class Ranges:
    def __init__(self, ranges: str) -> None:
        self.ranges: list[Range] = list(map(Range, ranges.split("\n")))

    def is_in_range(self, x: int) -> bool:
        return any(r.is_in_range(x) for r in self.ranges)

    def fresh_count(self, ids: str) -> int:
        return len(list(filter(self.is_in_range, map(int, ids.split("\n")))))

def part1():
    ranges, ids = Input("inputs/day5").as_string().split("\n\n")
    print(Ranges(ranges).fresh_count(ids))

part1()


