def push(val, button):
    if button == "[1->9]":
        return int(str(val).replace("1", "9"))
    if button == "[*6]":
        return val * 6
    if button == "[6]":
        if val == 0:
            return 6
        else:
            return 10 * val + 6
    if button == "[*9]":
        return val * 9
    if button == "[oct]":
        return int(oct(val)[2:])
    if button == "[3]":
        if val == 0:
            return 3
        else:
            return 10 * val + 3
    if button == "[bksp]":
        return val // 10
    if button == "[0->9]":
        if button == "[0->9]":
            return int(str(val).replace("0", "9"))
    if button == "[/2]":
        return val // 2
    if button == "[9]":
        if val == 0:
            return 9
        else:
            return 10 * val + 9
    raise NotImplementedError


# [1->9] [*6] [6] [*9] [oct] [3] [bksp] [0->9] [/2]

def main():
    with open('input.txt') as inputtxt:
        lines = inputtxt.read()

        buttons = lines[:-1].split(" ")

        reachable = {0}

        for i in buttons:
            x = push(0, i)
            reachable.add(x)
            for j in buttons:
                y = push(x, j)
                reachable.add(y)
                for k in buttons:
                    z = push(y, k)
                    reachable.add(z)

        res1 = sum(reachable)

        rounds = 0
        inf_reachable = set()
        new_ones = {0}
        while len(new_ones) > 0:
            inf_reachable = inf_reachable | new_ones
            new_ones = set()
            for x in inf_reachable:
                for button in buttons:
                    val = push(x, button)
                    if val < 10000 and val not in inf_reachable:
                        new_ones.add(val)
            rounds += 1

        res2 = sum(inf_reachable)

        print(res1)
        print(res2)


if __name__ == "__main__":
    main()
