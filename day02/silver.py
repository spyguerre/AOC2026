import sys


def main(input_file=None):
    day = 2
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    inlist: str = [line.strip() for line in input][0]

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
