import math
import numpy as np
import sys
import re


def main(input_file=None):
    day = 8
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    inlist = [line.strip() for line in input]

    seed = inlist[0].split("Seed: ")[1]
    trg_start = int(inlist[1].split("Password start: ")[1])
    trg_length = int(inlist[2].split("Password length: ")[1])

    trg = trg_start + trg_length

    step = 1
    while not len(seed) >= trg:
        seed += seed[step-1:2*step-1][::-1]
        step += 1

    print(seed[trg_start-1:trg-1])
    


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
