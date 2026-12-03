def main():
    with open('input.txt') as inputtxt:
        lines = inputtxt.readlines()

        height = len(lines)
        width = len(lines[0]) - 1

        res1 = 0
        for i, line in enumerate(lines):
            for j, ch in enumerate(line):
                if ch == '#':
                    for k in range(j + 1, 142):
                        if line[k] == '#':
                            side_l = k - j
                            if i + side_l < 141:
                                if lines[i + side_l][j] == '#' and lines[i + side_l][k] == '#':
                                    res1 += 1

        trees = set()
        for i, line in enumerate(lines):
            for j, ch in enumerate(line):
                if ch == '#':
                    trees.add((i, j))

        res2 = 0
        for s1 in trees:
            for s2 in trees:
                if s1 != s2 and (s1[0] + s1[1] + s2[0] + s2[1]) % 2 == 0:
                    s3 = (s1[0] + s2[0] + s2[1] - s1[1]) // 2, (s1[1] + s2[1] - s2[0] + s1[0]) // 2
                    s4 = (s1[0] + s2[0] - s2[1] + s1[1]) // 2, (s1[1] + s2[1] + s2[0] - s1[0]) // 2

                    if 0 <= s3[0] < height and 0 <= s3[1] < width and 0 <= s4[0] < height and 0 <= s4[1] < width:
                        if lines[s3[0]][s3[1]] == '#' and lines[s4[0]][s4[1]] == '#':
                            res2 += 1

        print(res1)
        print(res2 // 4)


if __name__ == "__main__":
    main()
