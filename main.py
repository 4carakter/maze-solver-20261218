import os


def solve(maze):
    # Pad with a wall border so neighbour steps need no bounds checks.
    rows = maze.split(b'\n')
    stride = len(rows[0]) + 2
    pad = b'#' * stride
    grid = bytearray(pad)
    for r in rows:
        grid += b'#'
        grid += r
        grid += b'#'
    grid += pad
    s = grid.find(83)  # 'S'
    e = grid.find(69)  # 'E'
    if s < 0 or e < 0:
        return -1
    n = len(grid)
    da = [-1] * n
    db = [-1] * n
    da[s] = 0
    db[e] = 0
    fa = [s]
    fb = [e]
    la = 0
    lb = 0
    best = -1
    # Bidirectional BFS: expand the smaller frontier one level at a time.
    # Open cells are '.' 'S' 'E' (all > '#'); walls and padding are '#'.
    while fa and fb:
        if len(fa) <= len(fb):
            if best >= 0 and la + lb + 1 >= best:
                break
            la += 1
            nxt = []
            ap = nxt.append
            for p in fa:
                q = p - 1
                if grid[q] > 35 and da[q] < 0:
                    o = db[q]
                    if o >= 0:
                        c = la + o
                        if best < 0 or c < best:
                            best = c
                    else:
                        da[q] = la
                        ap(q)
                q = p + 1
                if grid[q] > 35 and da[q] < 0:
                    o = db[q]
                    if o >= 0:
                        c = la + o
                        if best < 0 or c < best:
                            best = c
                    else:
                        da[q] = la
                        ap(q)
                q = p - stride
                if grid[q] > 35 and da[q] < 0:
                    o = db[q]
                    if o >= 0:
                        c = la + o
                        if best < 0 or c < best:
                            best = c
                    else:
                        da[q] = la
                        ap(q)
                q = p + stride
                if grid[q] > 35 and da[q] < 0:
                    o = db[q]
                    if o >= 0:
                        c = la + o
                        if best < 0 or c < best:
                            best = c
                    else:
                        da[q] = la
                        ap(q)
            fa = nxt
        else:
            if best >= 0 and la + lb + 1 >= best:
                break
            lb += 1
            nxt = []
            ap = nxt.append
            for p in fb:
                q = p - 1
                if grid[q] > 35 and db[q] < 0:
                    o = da[q]
                    if o >= 0:
                        c = lb + o
                        if best < 0 or c < best:
                            best = c
                    else:
                        db[q] = lb
                        ap(q)
                q = p + 1
                if grid[q] > 35 and db[q] < 0:
                    o = da[q]
                    if o >= 0:
                        c = lb + o
                        if best < 0 or c < best:
                            best = c
                    else:
                        db[q] = lb
                        ap(q)
                q = p - stride
                if grid[q] > 35 and db[q] < 0:
                    o = da[q]
                    if o >= 0:
                        c = lb + o
                        if best < 0 or c < best:
                            best = c
                    else:
                        db[q] = lb
                        ap(q)
                q = p + stride
                if grid[q] > 35 and db[q] < 0:
                    o = da[q]
                    if o >= 0:
                        c = lb + o
                        if best < 0 or c < best:
                            best = c
                    else:
                        db[q] = lb
                        ap(q)
            fb = nxt
    return best


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    mazes = data.strip(b'\n').split(b'\n\n')
    out = '\n'.join(str(solve(m)) for m in mazes if m) + '\n'
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name.rsplit('.', 1)[0] + '.out'), 'w') as f:
        f.write(out)


if __name__ == '__main__':
    main()
