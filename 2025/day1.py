from commons.inputs import Input
import re


class Safe:
    def __init__(self, start_position: int, count: int, commands: list[str]):
        self.start_position = start_position
        self.count = count
        self.commands = commands

    def new_position(self, position: int, direction: str, count: int) -> int:
        return (position + count if direction == 'R' else position - count) % self.count

    def at_zero(self) -> int:
        at_zero = 0
        position = self.start_position
        for c in self.commands:
            direction, clicks = re.compile(r"([L|R])(\d+)").match(c).groups()
            position = self.new_position(position, direction, int(clicks))
            at_zero += 1 if position == 0 else 0

        return at_zero

    def transition_through_zero(self) -> int:
        position = self.start_position
        transition_through_zero = self.at_zero()
        for c in self.commands:
            direction, clicks = re.compile(r"([L|R])(\d+)").match(c).groups()
            np = position + int(clicks) if direction == 'R' else position - int(clicks)

            transition_through_zero += abs(np // self.count) - (
                1 if position == 0 or (np > 0 and np % self.count == 0) else 0) if np < 0 or np > self.count else 0
            position = np % self.count

        return transition_through_zero


def part1():
    print(
        Safe(50, 100, Input('inputs/day1').as_list())
        .at_zero()
    )


def part2():
    print(
        Safe(50, 100, Input('inputs/day1').as_list())
        .transition_through_zero()
    )


# 6099 is right answer for part2
if __name__ == '__main__':
    part1()
    part2()
