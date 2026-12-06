import pandas as pd
import numpy as np


def get_neighbours(n, edges):
    for vert, ngg in edges.items():
        if vert == n:
            return ngg


def main():
    with open('input.txt') as inputtxt:
        lines = inputtxt.readlines()

        edges = {}
        for line in lines:
            dot, b = line[:-1].split("-")
            vx1 = int(dot)
            if vx1 not in edges:
                edges[vx1] = []
            vx2s = b.split(",")
            for vx2_str in vx2s:
                vx2 = int(vx2_str)
                edges[vx1].append(vx2)
                if vx2 not in edges:
                    edges[vx2] = [vx1]
                else:
                    edges[vx2].append(vx1)

        corners = set()
        side = set()
        for key, values in edges.items():
            if len(values) == 2:
                corners.add(key)
            elif len(values) == 3:
                side.add(key)

        width = len(side) // 4 + 2
        start = sorted(list(corners))[0]
        coordinates = {start: (0, 0)}
        inv_c = {(0, 0): start}

        second = get_neighbours(start, edges)[0]
        coordinates[second] = (0, 1)
        inv_c[(0, 1)] = second

        for j in range(2, width):
            ngb = get_neighbours(inv_c[(0, j - 1)], edges).copy()
            ngb.pop(ngb.index(inv_c[(0, j - 2)]))
            assert len(ngb) == 2
            next_ = 0 if ngb[0] in side or ngb[0] in corners else 1
            coordinates[ngb[next_]] = (0, j)
            inv_c[(0, j)] = ngb[next_]

        for i in range(1, width):
            for j in range(0, width):
                ngb = get_neighbours(inv_c[(i - 1, j)], edges).copy()
                if i > 1:
                    ngb.pop(ngb.index(inv_c[(i - 2, j)]))
                if j > 0:
                    ngb.pop(ngb.index(inv_c[(i - 1, j - 1)]))
                if j < width - 1:
                    ngb.pop(ngb.index(inv_c[(i - 1, j + 1)]))
                assert len(ngb) == 1
                coordinates[ngb[0]] = (i, j)
                inv_c[(i, j)] = ngb[0]

        print(inv_c[(width // 2, width // 2)])

        # a_mx * v_i + b = u_i  : for i in range(4)
        v1 = pd.DataFrame(coordinates[1])
        v2 = pd.DataFrame(coordinates[2])
        v3 = pd.DataFrame(coordinates[3])
        v4 = pd.DataFrame(coordinates[2026])

        u1 = pd.DataFrame((47, 30))
        u2 = pd.DataFrame((29, 59))
        u3 = pd.DataFrame((56, 35))

        x1 = v1 - v2
        x2 = v1 - v3

        y1 = u1 - u2
        y2 = u1 - u3

        x = pd.concat([x1, x2], axis=1)
        y = pd.concat([y1, y2], axis=1, ignore_index=True)
        invx = pd.DataFrame(np.linalg.pinv(x.values))
        a_mx = y.dot(invx)

        b = u1 - a_mx.dot(v1)

        u4 = a_mx.dot(v4) + b
        print(",".join([str(int(x + 1e-7)) for x in list(u4[0])]))


if __name__ == "__main__":
    main()
