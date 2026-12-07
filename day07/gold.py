import sys
import re
from typing import *
import gurobipy as gp
from gurobipy import GRB


def main(input_file=None):
    day = 7
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    inlist = [line.strip() for line in input]

    model = gp.Model()

    # Maps points to their X and Y gurobi variables
    vars: Dict[str, Tuple[gp.Var, gp.Var]] = {}

    # Iterate over the input and create gurobi variables / constraints along the way
    for line in inlist:
        # Absolute coordinates
        m = re.match(r"^(\w+) is at (\d+),(\d+)", line)
        if m is not None:
            p, x, y = m.groups()
            x, y = int(x), int(y)

            if p not in vars.keys():
                vars[p] = (model.addVar(lb=-GRB.INFINITY, name=f"{p}.x"), model.addVar(lb=-GRB.INFINITY, name=f"{p}.y"))
            
            model.addConstr(vars[p][0] == x)
            model.addConstr(vars[p][1] == y)

            continue

        # Relative coordinates
        m = re.match(r"^(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line)
        if m is not None:
            a, x, y, b = m.groups()
            x, y = int(x), int(y)

            if a not in vars.keys():
                vars[a] = (model.addVar(lb=-GRB.INFINITY, name=f"{a}.x"), model.addVar(lb=-GRB.INFINITY, name=f"{a}.y"))
            if b not in vars.keys():
                vars[b] = (model.addVar(lb=-GRB.INFINITY, name=f"{b}.x"), model.addVar(lb=-GRB.INFINITY, name=f"{b}.y"))

            model.addConstr(vars[a][0] == x + vars[b][0])
            model.addConstr(vars[a][1] == y + vars[b][1])

            continue

        # Between relation
        m = re.match(r"^(\w+) is between (\w+) and (\w+)", line)
        if m is not None:
            a, b, c = m.groups()

            if a not in vars.keys():
                vars[a] = (model.addVar(lb=-GRB.INFINITY, name=f"{a}.x"), model.addVar(lb=-GRB.INFINITY, name=f"{a}.y"))
            if b not in vars.keys():
                vars[b] = (model.addVar(lb=-GRB.INFINITY, name=f"{b}.x"), model.addVar(lb=-GRB.INFINITY, name=f"{b}.y"))
            if c not in vars.keys():
                vars[c] = (model.addVar(lb=-GRB.INFINITY, name=f"{c}.x"), model.addVar(lb=-GRB.INFINITY, name=f"{c}.y"))

            model.addConstr(2*vars[a][0] == vars[b][0] + vars[c][0])
            model.addConstr(2*vars[a][1] == vars[b][1] + vars[c][1])
            
            continue

    model.optimize()

    if model.Status == GRB.OPTIMAL:
        print(f"{int(vars['X'][0].X)},{int(vars['X'][1].X)}")


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
