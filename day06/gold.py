import numpy as np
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


    # Save all 8 possible rotations of the grid
    rotations: List[np.Array] = []
    for k in range(4):
        rotations.append(np.rot90(grid, k))
        rotations.append(np.flip(np.rot90(grid, k), axis=0))

    # Try to find the rotation that matches the coordinates defined in the subject
    for g in rotations:
        coos_1 = find(g, 1)
        coos_2 = find(g, 2)
        coos_3 = find(g, 3)
        coos_2026 = find(g, 2026)

        # Check if the coordinate system defined by the three points match this grid
        # Perform all checks relatively, because no center is defined
        if coos_2[0] - coos_1[0] == 29 - 47 and coos_2[1] - coos_1[1] == 59 - 30 \
       and coos_3[0] - coos_1[0] == 56 - 47 and coos_3[1] - coos_1[1] == 35 - 30:
            print(coos_2026[0] - coos_1[0] + 47, coos_2026[1] - coos_1[1] + 30)
            break


def get_fewest_conn_neighbours(node: int, dico: Dict[int, List[int]], placed: Set[int]) -> Tuple[int, int]:
    neighbours: List[int] = dico[node]

    min_conn: int = 5
    best_node: Optional[int] = None
    for n in neighbours:
        if len(dico[n]) < min_conn and n not in placed:
            min_conn = len(dico[n])
            best_node = n

    return min_conn, best_node
    

def find(g: np.Array, node: int) -> Tuple[int, int]:
    for i in range(len(g)):
        for j in range(len(g[0])):
            if g[i][j] == node:
                return i, j


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
