def push(val, button):
    if len(button) == 1:
        return 10 * val + int(button)
    if button[0] == "*":
        return val * int(button[1:])
    if button[0] == "/":
        return val // int(button[1:])
    if len(button) == 4:
        return int(str(val).replace(button[0], button[3]))
    if button == "oct":
        return int(oct(val)[2:])
    if button == "bksp":
        return val // 10
    raise NotImplementedError


def main():
    with open('input.txt') as inputtxt:
        buttons = [b[1:-1] for b in inputtxt.read()[:-1].split(" ")]

        rounds = 0
        inf_reachable = set()
        new_ones = {0}
        while len(new_ones) > 0:
            inf_reachable = inf_reachable | new_ones
            if rounds == 3:
                res1 = sum(inf_reachable)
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
