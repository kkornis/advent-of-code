def main():
    with open('input.txt') as inputtxt:
        lines = inputtxt.readlines()

        counts = {}
        for line in lines:
            if line in counts:
                counts[line] += 1
            else:
                counts[line] = 1

        s = sorted(counts, key=lambda x: counts[x], reverse=False)
        res = 1
        for i in range(3):
            res = res * int(s[i])
            print(s[i])
        print(res)


if __name__ == "__main__":
    main()
