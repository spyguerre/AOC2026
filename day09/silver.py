import math
import numpy as np
import sys
import re


def main(input_file=None):
    day = 9
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    inmap = [[c for c in line.strip()] for line in input]
    inmap = Map2d(inmap)

    inmap.process_traces()
    print(inmap.get_total_print_time())
    inmap.print()


# Utility class representing a 2D matrix
class Map2d():
    d4 = [(0, 1), (-1, 0), (0, -1), (1, 0)]

    conn = {
        '#': [False, False, False, False],
        '.': [None, None, None, None],
        '|': [False, True, False, True],
        '-': [True, False, True, False],
        'F': [True, False, False, True],
        '7': [False, False, True, True],
        'L': [True, True, False, False],
        'J': [False, True, True, False]
    }

    conn_inv = dict([(tuple(v), k) for k, v in zip(conn.keys(), conn.values())])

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

    def get_print_time(self, coos):
        trace = self.get(coos, k=0)
        
        base_time: int = None
        match trace:
            case '#' | '.':
                base_time = 0
            case '|':
                base_time = 2
            case '-':
                base_time = 3
            case 'F':
                base_time = 5
            case '7':
                base_time = 7
            case 'L':
                base_time = 11
            case 'J':
                base_time = 13
        
        return (coos[0] + 1000*coos[1] + 1) * base_time

    def get_total_print_time(self):
        return sum([sum([self.get_print_time((i, j)) for j in range(self.width())]) for i in range(self.height())])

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

    def process_traces(self):
        changed: bool = True

        while changed:
            changed = False

            for i in range(self.height()):
                for j in range(self.width()):
                    if self.get((i, j), k=0) != '.':
                        continue

                    # Booleans indicating whether there is a connection going towards each of the 4 directions;
                    # True for connection, False for known blocking, None for unknown adjacent tile
                    connections = [
                        self.get_conn_status((i, j), dir)
                        for dir in range(4)
                    ]

                    conn_count, block_count = connections.count(True), connections.count(False)

                    if conn_count == 2:
                        connections = [c if c is not None else False for c in connections]
                        trace = self.conn_inv[tuple(connections)]
                        self.set((i, j), trace, k=0)
                        changed = True
                    
                    elif block_count == 2:
                        connections = [c if c is not None else True for c in connections]
                        trace = self.conn_inv[tuple(connections)]
                        self.set((i, j), trace, k=0)
                        changed = True


    def get_conn_status(self, coos, dir):
        i, j = coos
        di, dj = self.d4[dir]

        if not self.coos_in_map((i+di, j+dj)):
            return False

        return self.conn[self.get((i+di, j+dj), k=0)][(dir+2)%4]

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
