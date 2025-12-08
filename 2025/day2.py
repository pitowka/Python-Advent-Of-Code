import re

from commons.inputs import Input


class IdRange:
    def __init__(self, ids: str):
        self.start, self.end = map(int, ids.split('-'))

    def __repr__(self):
        return f'{self.start}-{self.end}'

    def wrong_ids_part1(self) -> list[int]:
        return list(
            filter(lambda i: re.compile(r"^(\d+)\1$").match(str(i)), range(self.start, self.end + 1)))

    def wrong_ids_part2(self) -> list[int]:
        return list(
            filter(lambda i: re.compile(r"^(\d+)(\1)+$").match(str(i)), range(self.start, self.end + 1)))


def part1():
    print(
        sum([wid for idr in map(IdRange, Input('inputs/day2').as_string().split(','))
             for wid in idr.wrong_ids_part1()])
    )


def part2():
    print(
        sum([wid for idr in map(IdRange, Input('inputs/day2').as_string().split(','))
             for wid in idr.wrong_ids_part2()])
    )


if __name__ == '__main__':
    part1()
    part2()
