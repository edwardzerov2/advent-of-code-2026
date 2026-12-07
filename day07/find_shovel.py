from functools import cache
from fractions import Fraction

locations = {}

with open("input.txt") as file:
    for line in file:
        name, rule = line.strip().split(" is ")
        locations[name] = rule.split()


@cache
def resolve(name):
    rule = locations[name]

    # Absolute coordinates
    if rule[0] == "at":
        return tuple(map(Fraction, rule[1].split(",")))

    # Midpoint between two locations
    if rule[0] == "between":
        a = resolve(rule[1])
        b = resolve(rule[3])

        return tuple((x + y) / 2 for x, y in zip(a, b))

    # Relative coordinates
    offset = map(int, rule[0].split(","))
    origin = resolve(rule[2])

    return tuple(x + y for x, y in zip(origin, offset))


print(",".join(map(str, resolve("SHOVEL"))))
