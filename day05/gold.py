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

    results: Set[int] = set([0])
    flag: bool = True
    while flag:
        # Extract the list of current possible values in the results set
        possible_values: List[int] = list(results)

        # Try each button for each possible value
        for val in possible_values:
            for button in buttons:
                new_val = op(button, val)
                results.add(new_val)

        # Update the flag, to keep going while we find new results
        flag = len(possible_values) != len(results)

    print(sum(results))


# Performs the operation defined by button on input, and returns the result
# Includes 4-characters safety measure
def op(button: str, input: int):
    output: Optional[int] = None

    m = re.match(r"\[(\d)\]", button)
    if m is not None:
        output = int(str(input) + m.groups()[0])

    m = re.match(r"\[\*(\d)\]", button)
    if m is not None:
        output = input * int(m.groups()[0])

    m = re.match(r"\[\/(\d)\]", button)
    if m is not None:
        output = input // int(m.groups()[0])
    
    m = re.match(r"\[(\d)->(\d)\]", button)
    if m is not None:
        output = int(str(input).replace(m.groups()[0], m.groups()[1]))
    
    m = re.match(r"\[\/(\d)\]", button)
    if m is not None:
        output = input // int(m.groups()[0])

    if button == "[oct]":
        output = int(oct(input)[2:])

    if button == "[bksp]":
        output = int("0" + str(input)[:-1])

    assert output is not None, "Wrong op?"

    return output if len(str(output)) <= 4 else input


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
