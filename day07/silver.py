import sys
import re
from typing import *


def main(input_file=None):
    day = 7
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    inlist = [line.strip() for line in input]

    # Maps each point to their clue
    # First element in tuple is for absolute coordinates (x, y)
    # Second element in tuple is for relative coordinates (x, y, origin)
    # Third element in tuple is for between relation (left, right)
    dico: Dict[str, Tuple[Optional[Tuple[int, int]], Optional[Tuple[int, int, str]], Optional[Tuple[str, str]]]] = {}

    for line in inlist:
        # Absolute coordinates
        m = re.match(r"^(\w+) is at (\d+),(\d+)", line)
        if m is not None:
            dico[m.groups()[0]] = ((int(m.groups()[1]), int(m.groups()[2])), None, None)
            continue

        # Relative coordinates
        m = re.match(r"^(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line)
        if m is not None:
            dico[m.groups()[0]] = (None, (int(m.groups()[1]), int(m.groups()[2]), m.groups()[3]), None)
            continue

        # Between relation
        m = re.match(r"^(\w+) is between (\w+) and (\w+)", line)
        if m is not None:
            dico[m.groups()[0]] = (None, None, (m.groups()[1], m.groups()[2]))
            continue
    
    res = calc_coos("SHOVEL", dico)
    print(f"{res[0]},{res[1]}")
    

# Compute recursively the coordinates of a point
def calc_coos(point: str, dico: Dict[str, Tuple[Optional[Tuple[int, int]], Optional[Tuple[int, int, str]], Optional[Tuple[str, str]]]]) -> Tuple[int, int]:
    info = dico[point]
    if info[0] is not None:
        return info[0]
    
    elif info[1] is not None:
        coos_from = calc_coos(info[1][2], dico)
        return (info[1][0] + coos_from[0], info[1][1] + coos_from[1])

    else:
        coos_p1 = calc_coos(info[2][0], dico)
        coos_p2 = calc_coos(info[2][1], dico)
        return ((coos_p1[0] + coos_p2[0])//2, (coos_p1[1] + coos_p2[1])//2)


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
