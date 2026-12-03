from collections import Counter


def calc_winner(reindeers, time_l):
    maxx = -1000
    winners = []
    for speed, duration, rest in reindeers:
        whole_periods = time_l // (duration + rest)
        rem = time_l % (duration + rest)
        leng = (whole_periods * duration + min(rem, duration)) * speed

        if leng >= maxx:
            if leng == maxx:
                winners.append(rest)
            else:
                winners = [rest]
            maxx = leng
    return maxx, winners


def main():
    with open('input.txt') as inputtxt:
        reindeers = []
        for line in inputtxt.readlines():
            words = line.split()
            reindeers.append([int(words[3]), int(words[6]), int(words[13])])
        print("Part one: ", calc_winner(reindeers, 2503)[0])

        scores = Counter()
        for i in range(2503):
            winners = calc_winner(reindeers, i + 1)[1]
            for winner in winners:
                scores[winner] += 1
        maxx = max(scores.values())
        print("Part two: ", maxx)


if __name__ == "__main__":
    main()
