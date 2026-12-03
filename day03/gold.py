import sys
from typing import *


def main(input_file=None):
    day = 3
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    inmap = [[c for c in line.strip()] for line in input]
    inmap = Map2d(inmap)

    squares: Set[Tuple] = set()

    # List of all trees in the map
    trees = inmap.find_all('#', 0)

    # Define squares with each pair of two distinct trees
    for k0 in range(len(trees)):
        for k1 in range(len(trees)):
            if k0 == k1:
                continue

            # First chosen tree = T0
            i0, j0 = trees[k0]

            # Second chosen tree = T1
            i1, j1 = trees[k1]

            i_diff = i1 - i0
            j_diff = j1 - j0

            # Third tree = T2 = T1 + (T2-T1 vector)*i*pi/2
            i2, j2 = i1 - j_diff, j1 + i_diff  

            # Forth tree = T3 = T0 + (T2-T1 vector)*i*pi/2
            i3, j3 = i0 - j_diff, j0 + i_diff

            if not inmap.coos_in_map((i2, j2)) or not inmap.coos_in_map((i3, j3)):
                continue

            if inmap.get((i2, j2), 0) == inmap.get((i3, j3), 0) == '#':
                # Sort the edges of the square before storing them in a set, so that we avoid duplicate squares.
                edges = tuple(sorted([(i0, j0), (i1, j1), (i2, j2), (i3, j3)]))
                squares.add(edges)

    # Number of distinct squares
    print(len(squares))


# Utility class representing a 2D matrix
class Map2d():
    d4 = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    d8 = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]

    def __init__(self, inmap):
        self.inmap = [[[value, sys.maxsize] for value in row] for row in inmap]

    # Returns the height of the input map
    def height(self):
        return len(self.inmap)
    
    # Returns the width of the input map
    def width(self):
        return len(self.inmap[0])

    # Returns whether the given coordinates are inside the map
    def coos_in_map(self, coos):
        return 0 <= coos[0] < self.height() and 0 <= coos[1] < self.width()

    # Getter for node (or index k of node if k!=None) at coordinates coos
    def get(self, coos, k=None):
        if k is not None:
            return self.inmap[coos[0]][coos[1]][k]
        else:
            return self.inmap[coos[0]][coos[1]]

    # Sets index i (or node if k=None) of cell at coordinates coos to input value (or node if k=None)
    def set(self, coos, value, k=None):
        if k is not None:
            self.inmap[coos[0]][coos[1]][k] = value
        else:
            self.inmap[coos[0]][coos[1]] = value

    # Returns a flattened list of all the nodes in the map
    def iter(self):
        res = []
        for row in self.inmap:
            res.extend(row)
        return res

    # Returns the first occurence (in reading order) of a node containing a given value at index k
    def find_first(self, value, k=0):
        for i, row in enumerate(self.inmap):
            for j, node in enumerate(row):
                if node[k] == value:
                    return [i, j]

    # Returns the list of all occurences (in reading order) of nodes containing a given value at index k
    def find_all(self, value, k=0):
        res = []
        for i, row in enumerate(self.inmap):
            for j, node in enumerate(row):
                if node[k] == value:
                    res.append([i, j])
        return res

    # Resets indices > 1 of each node
    def reset(self):
        for row in self.inmap:
            for node in row:
                for k in range(len(node)):
                    if k == 0:
                        continue
                    elif k == 1:
                        node[k] = sys.maxsize
                    else:
                        node[k] = 0  # Reset other indices at 0 by default

    # Performs dijkstra's algorithm with allowed directions dirs and a given starting point start
    # Saves distance in each node at index 1
    def dijkstra(self, dirs, start):
        start_dist = 0  # Start distance definition
        self.set(start, start_dist, 1)
        file = [start]

        while file:
            pos = file.pop(0)
            cur_dist = self.get(pos, 1)

            for dir in dirs:
                new_coos = self.add_coos(pos, dir)

                if not self.coos_in_map(new_coos):  # Ensure new coos are inside the map
                    continue
                
                trans_cond = self.get(new_coos, 0) != "#"  # Transition condition definition
                if self.get(new_coos, 1) == sys.maxsize and trans_cond:  # Ensure it is a new node
                    file.append(new_coos)  # Add node to discover

                    # Compute new distance
                    new_dist = cur_dist + 1  # Distance rule definition
                    self.set(new_coos, new_dist, 1)
    
    # Displays the map according to index k, with a min padding pad, and with col_str between columns
    def print(self, k=0, pad=0, col_str=""):
        for row in self.inmap:
            prt_str = ""

            for j, node in enumerate(row):
                if j != 0:
                    prt_str += col_str
                
                prt_str += f"{str("inf" if type(node[k]) is int and node[k] == sys.maxsize else node[k]):>{pad}}"

            print(prt_str)

    # Adds two sets of coordinates and returns them
    @staticmethod
    def add_coos(coos1, coos2):
        return [coos1[i] + coos2[i] for i in range(min(len(coos1), len(coos2)))]

    # Returns a deep copy of a 2D list
    @staticmethod
    def deep_copy(inmap):
        return [[cell for cell in row] for row in inmap]


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
