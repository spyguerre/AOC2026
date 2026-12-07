# Day 07

## Times

- Silver: 22:27

- Gold: 04:04:41

## Experience

Silver was rather easy, a simple recursion did the trick.

For gold though, I spent a while trying to compute points one by one until eventually finding X.
My whole method added the following to silver's basic computations:
- Relative relations computable from the other way around
- Between relations computable from all three directions
- Finding and using aliases (e.g. whenever there are between relations such as A-C-D and either B-C-D or D-C-B, then A = B)
- Also built "chain" relations, whenever there would be between relations such as A-B-C and B-C-D; but there wasn't any in my input.

Turns out you just needed a solver for this one, which is a little bit disappointing.
Learning to change approach is hard (and frustrating :').
Each year I could tunnel on a good-looking solution for a puzzle, when using a solver is just THE inevitable solution :/
