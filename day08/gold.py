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
    trg_start = 100000000000000 + int(inlist[1].split("Password start: ")[1])
    trg_length = int(inlist[2].split("Password length: ")[1])

    print("".join([find_char(k, seed) for k in range(trg_start, trg_start+trg_length)]))


# Find the character at input index, by successively calling find_prev_index until we find the one in the original seed
def find_char(k: int, seed: str) -> str:
    seed_len = len(seed)
    original_index = k

    while not original_index <= seed_len:
        original_index = find_prev_index(original_index, seed_len)

    return seed[original_index-1]


# Compute the index from which the character at input index was copied
#
# A character copied at position k € [step_write_start(n), step_write_start(n) + n]
# comes from position 2*n - (k - step_write_start(n-1))
# i.e. the end position of copy range - as far back as we need to go in reverse order
def find_prev_index(k: int, seed_len: int) -> int:
    step = find_step(k, seed_len)
    return 2*step - (k - step_write_start(step-1, seed_len))


# Find the step at which the character at input index is written
#
# Let n be the step, let u_n be the result of step_write_start(n, 0)
# We want n so that u_n <= k < u_(n+1)
#         => n²/2 < u_n <= k < u_(n+1)
#         => n   < sqrt(2 k) < sqrt(2 u_(n+1))
def find_step(k: int, seed_len: int) -> int:
    k_offset = k - seed_len
    n_approx = int(math.sqrt(2*k_offset)) - 1
    a, b, c = step_write_start(n_approx, 0), step_write_start(n_approx+1, 0), step_write_start(n_approx+2, 0)

    if a < k_offset <= b:
        return n_approx + 1
    elif b < k_offset <= c:
        return n_approx + 2


# For an input step, computes which character it first writes
#
# Step n writes letters from step_write_start(n) = seed_len + n*(n+1)//2, to step_write_start(n+1)-1,
# by copying characters in reverse order from n to 2*n - 1
def step_write_start(n: int, seed_len: int) -> int:
    return seed_len + n*(n+1)//2


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
