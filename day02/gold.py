import math
import numpy as np
import sys
import re
from typing import *


def main(input_file=None):
    day = 2
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    inlist: List[str] = [c for c in [line.strip() for line in input][0]]

    # Rearrange the move instructions so that the robot travels the farthest each time.
    # As long as we habe r's, they are always our first choice, since the robot starts on a 'r' and, this way, stays on a 'r'.
    # Next we choose v's (which is always the farthest color starting from a 'v', or a 'r' with no more 'r' instruction available); then b's, then g's and so on.
    # This trick also works in case a color is absent from the input :)
    inlist.sort(key=lambda c: ['r', 'v', 'b', 'g', 'y', 'o'].index(c))
    
    order = "roygbvroygbv"

    pos: int = 0
    cur_wp: str = 'r'

    for c in inlist:
        # Cut the "order" so that its length corresponds to the number of tiles to move forward by
        pos += len(order.split(cur_wp)[1].split(c)[0]) + 1
        cur_wp = c

    print(pos)


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
