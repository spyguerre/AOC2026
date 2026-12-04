import sys


def main(input_file=None):
    day = 4
    intest = open(f"day{day:02d}/test_input.txt", "r").readlines()
    inreal = open(f"day{day:02d}/input.txt", "r").readlines()
    incustom = open(input_file, "r").readlines() if input_file else None

    # Input mode
    input = inreal

    instructions = [line.strip() for line in input]

    cost = 0

    # For each instruction, check pattern sizes from 1 to instruction length and choose the first accepted one
    for instr in instructions:
        for pattern_size in range(1, len(instr)+1):
            if is_pattern(instr, pattern_size):
                cost += pattern_size
                break

    print(cost)


def is_pattern(word: str, pattern_size: int):
    # Sample pattern of the right size, to be changed whenever a constraint adds up
    pattern: str = "".join(['?'] * pattern_size)

    for i, c in enumerate(word):
        # Constraint in word matches the one in pattern, pass
        if c == pattern[i % len(pattern)]:
            continue
        
        # No constraint in word, pass
        elif c == '?':
            continue

        # No constraint yet in the pattern and there is one in the word, add the constraint and pass char
        elif pattern[i % len(pattern)] == '?':
            pattern = pattern[:i % len(pattern)] + c + pattern[i % len(pattern) + 1:]
            continue

        # In other cases, the constraint in the pattern isn't respected inthe word; reject pattern size.
        else:
            return False

    # Reached the end of word while respecting each constraint; accept pattern size.
    return True


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(input_file)
