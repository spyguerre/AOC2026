import sys
from typing import *


def main(input_file=None):
    day = 6
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    inlist = [line.strip() for line in input]

    dico: Dict[int, List[int]] = {}

    for line in inlist:
        fst = int(line.split('-')[0])
        snd = [int(k) for k in line.split('-')[1].split(',')]

        for k in snd:
            if fst not in dico.keys():
                dico[fst] = []

            if k not in dico.keys():
                dico[k] = []

            dico[fst].append(k)
            dico[k].append(fst)

    grid: List[List[int]] = []
    placed: Set[int] = set()

    # First, start from an angle; find the first node that has only 2 connections
    start: Optional[int] = None
    for node in dico.keys():
        if len(dico[node]) == 2:
            start = node
            break

    # Set the starting angle in top-left
    grid.append([])
    grid[0].append(start)
    placed.add(start)
    
    # Then, construct the first line
    # Start's first connection will be the second element in our first line,
    # then the next elements will be determined by the one which have the less connections
    grid[0].append(dico[start][0])
    placed.add(dico[start][0])
    reached_top_right_corner: bool = False
    while not reached_top_right_corner:
        last_node: int = grid[0][-1]

        min_conn, best_node = get_fewest_conn_neighbours(last_node, dico, placed)

        grid[0].append(best_node)
        placed.add(best_node)

        reached_top_right_corner = min_conn == 2

    # Then, keep filling the grid the same way
    while sum(placed) != sum(dico.keys()):
        # We need to add a new line
        grid.append([])
        # Start it off by finding the element that has the less connections in the neighbours
        # of the previous line's start and isn't placed yet
        min_conn, best_node = get_fewest_conn_neighbours(grid[-2][0], dico, placed)

        grid[-1].append(best_node)
        placed.add(best_node)

        # Continue until we reach the right edge,
        # by adding the nodes that are connected to the previous row
        reached_right_edge: bool = False
        while not reached_right_edge:
            last_node: int = grid[-1][-1]
            adj_n_prev_row: int = grid[-2][len(grid[-1])]

            for n in dico[last_node]:
                if adj_n_prev_row in dico[n] and n not in placed:
                    grid[-1].append(n)
                    placed.add(n)
                    break

            reached_right_edge = len(dico[grid[-1][-1]]) == len(dico[last_node]) - 1

    print(grid[len(grid)//2][len(grid[0])//2])


def get_fewest_conn_neighbours(node: int, dico: Dict[int, List[int]], placed: Set[int]) -> Tuple[int, int]:
    neighbours: List[int] = dico[node]

    min_conn: int = 5
    best_node: Optional[int] = None
    for n in neighbours:
        if len(dico[n]) < min_conn and n not in placed:
            min_conn = len(dico[n])
            best_node = n

    return min_conn, best_node


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
