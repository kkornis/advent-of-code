from collections import Counter
import itertools


def main():
    with open('input.txt') as inputtxt:
        graph = Counter()

        iterable = []
        for line in inputtxt.readlines():
            words = line.split()
            v1 = words[0]
            v2 = words[-1][:-1]
            weight = (-1 if words[2] == "lose" else 1) * int(words[3])
            if v1 > v2:
                v1, v2 = v2, v1
            graph[(v1, v2)] += weight
            if v1 not in iterable:
                iterable.append(v1)
            if v2 not in iterable:
                iterable.append(v2)

        maxx = -1e10
        maxx2 = -1e10
        for x in itertools.permutations(iterable):
            summ = 0
            summ2 = 0
            for i, v in enumerate(x):
                a, b = v, x[i - 1]
                if a > b:
                    a, b = b, a
                summ += graph[(a, b)]
                if i != 0:
                    summ2 += graph[(a, b)]

            if summ > maxx:
                maxx = summ
            if summ2 > maxx2:
                maxx2 = summ2
        print(maxx)
        print(maxx2)


if __name__ == "__main__":
    main()
