def main():
    with open('input.txt') as inputtxt:
        lines = inputtxt.readlines()

        inp = lines[0]
        pattern = "roygbv"

        state = "r"
        res = 0
        for ch in inp:
            if ch == "\n":
                continue
            jp = pattern.index(ch) - pattern.index(state)
            if jp <= 0:
                jp += 6
            state = ch
            res += jp

        res2 = ((len(inp) - 1) - 5) * 6 + 5 * 5

        print(res)
        print(res2)


if __name__ == "__main__":
    main()
