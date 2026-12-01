import sys
from typing import *


def main(input_file=None):
    day = 1
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    inlist = [int(line.strip()) for line in input]

    dico: Dict[int, int] = {}  # Maps each ID to the number of times they've appeared

    for id in inlist:
        dico[id] = dico.get(id, 0) + 1

    maxes: List[int] = []
    for i in range(3):
        cur_max = min(dico, key=dico.get)
        dico.pop(cur_max)
        maxes.append(cur_max)

    print(maxes[0] * maxes[1] * maxes[2])


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
