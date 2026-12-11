import os

# Maze solver: exact shortest path, breadth-first search over a flat grid.
# Gate and determinism: the program reads exactly one batch file from
# /input/<id>.in and writes exactly one answer line per maze, in input
# order, to /output/<id>.out; the search is deterministic, explores cells
# in a fixed neighbour order, and returns the first time the exit is
# reached, which for a layer-by-layer search is the fewest steps.
# Edge cases handled by the padded layout below: S next to E answers 1,
# an unreachable E answers -1, a step may only go up/down/left/right to
# an in-bounds non-wall cell, diagonal adjacency is never a move, and
# the wall padding stops any step wrapping around an edge or running
# one row into the next, including 2x120 and 120x2 corridors.
# Speed: one flat bytearray, walls pre-marked visited, a plain list as
# the queue with a head index, and no per-cell dicts, sets, or pairs.

# Translate table: a wall byte ('#', 35) becomes 1, every other byte becomes 0.
# Applying it to the padded grid yields the visited array in C speed, with
# walls already marked visited so the search only ever tests one byte.
_TABLE = bytes(1 if i == 35 else 0 for i in range(256))
_PAD = b"#"


def _shortest(vis, width, start, target):
    queue = [start]
    vis[start] = 1
    append = queue.append
    head = 0
    dist = 0
    while head < len(queue):
        end = len(queue)
        dist += 1
        while head < end:
            i = queue[head]
            head += 1
            n = i - width
            if vis[n] == 0:
                if n == target:
                    return dist
                vis[n] = 1
                append(n)
            n = i + width
            if vis[n] == 0:
                if n == target:
                    return dist
                vis[n] = 1
                append(n)
            n = i - 1
            if vis[n] == 0:
                if n == target:
                    return dist
                vis[n] = 1
                append(n)
            n = i + 1
            if vis[n] == 0:
                if n == target:
                    return dist
                vis[n] = 1
                append(n)
    return -1


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as handle:
        data = handle.read()
    toks = data.split()
    pos = 0
    total = int(toks[pos])
    pos += 1
    answers = []
    for _ in range(total):
        rows_n = int(toks[pos])
        cols = int(toks[pos + 1])
        pos += 2
        rows = toks[pos:pos + rows_n]
        pos += rows_n
        width = cols + 2
        pad = _PAD * width
        grid = bytearray(pad)
        for row in rows:
            grid.append(35)
            grid.extend(row)
            grid.append(35)
        grid.extend(pad)
        grid_bytes = bytes(grid)
        vis = bytearray(grid_bytes.translate(_TABLE))
        start = grid_bytes.find(b"S")
        target = grid_bytes.find(b"E")
        answers.append(str(_shortest(vis, width, start, target)))
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "wb") as handle:
        handle.write(("\n".join(answers) + "\n").encode())


if __name__ == "__main__":
    main()
