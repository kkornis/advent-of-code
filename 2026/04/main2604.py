COLORS = ["r", "o", "y", "g", "b", "v"]


def process(line: str):
    variants = sum([1 if x in line else 0 for x in COLORS])
    if variants < 2:
        return 1

    for i in range(variants, len(line) + 1):
        trial = ["?"] * i
        found = True
        for k, l in enumerate(line):
            if l != "?":
                if trial[k % i] != "?" and trial[k % i] != l:
                    found = False
                    break
                else:
                    trial[k % i] = l
        if found:
            return i


def main():
    with open('input.txt') as inputtxt:
        lines = inputtxt.readlines()

        res1 = 0

        for line in lines:
            res1 += process(line[:-1])

        print(res1)
        print(process("".join([line[:-1] for line in lines])))


if __name__ == "__main__":
    main()
