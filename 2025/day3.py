from commons.inputs import Input


class BatteryBank:
    def __init__(self, ratings: str):
        self.ratings = ratings

    def voltage_of(self, banks: int) -> int:
        ret_val = 0
        last_index = 0
        for i in range(banks - 1, -1, -1):
            idx, max_number = max(enumerate(map(int, self.ratings[last_index:len(self.ratings)-i])), key=lambda x: x[1])

            last_index = last_index + idx + 1
            ret_val = ret_val * 10 + max_number
        return ret_val

def part1():
    print(
        sum(
            map(lambda x: x.voltage_of(2),
                map(BatteryBank, Input('inputs/day3').as_list()))
        )
    )

def part2():
    print(
        sum(
            map(lambda x: x.voltage_of(12),
                map(BatteryBank, Input('inputs/day3').as_list()))
        )
    )

part1()
part2()


