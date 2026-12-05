import sys
import re
from typing import *


def main(input_file=None):
    day = 5
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    buttons: List[str] = [line.strip() for line in input][0].split(" ")

    # Really bad idea to produce all combinations of 3 button presses beforehand,
    # but I mindblocked silver so hard today, might as well let that here
    # (actually, really bad idea AND way to do it LMAO)
    combinations: List[List[str]] = [[button] for button in buttons]
    for _ in range(2):
        new_combinations = []
        for button in buttons:
            for combination in combinations:
                new_combinations.append(combination + [button])
        combinations = new_combinations

    # Try every combination of 3 button presses, and add the result to the set after each operation
    results: Set[int] = set()
    for combination in combinations:
        val: int = 0
        for button in combination:
            val = op(button, val)
            results.add(val)

    print(sum(results))


# Performs the operation defined by button on input, and returns the result
def op(button: str, input: int):
    m = re.match(r"\[(\d)\]", button)
    if m is not None:
        return int(str(input) + m.groups()[0])

    m = re.match(r"\[\*(\d)\]", button)
    if m is not None:
        return input * int(m.groups()[0])

    m = re.match(r"\[\/(\d)\]", button)
    if m is not None:
        return input // int(m.groups()[0])
    
    m = re.match(r"\[(\d)->(\d)\]", button)
    if m is not None:
        return int(str(input).replace(m.groups()[0], m.groups()[1]))
    
    m = re.match(r"\[\/(\d)\]", button)
    if m is not None:
        return input // int(m.groups()[0])

    if button == "[oct]":
        return int(oct(input)[2:])

    if button == "[bksp]":
        return int("0" + str(input)[:-1])

    assert False, "Wrong op?"


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
