from os import listdir

name = listdir("/input")[0]
with open("/input/" + name, "rb") as fh:
    data = fh.read()

head = data[: data.find(b"\n")].split()
n = int(head[0])
m = int(head[1])

if n == 1:
    answer = 0
    us = vs = ws = []
elif m < n - 1:
    # Too few edges to connect every vertex, whatever they weigh.
    answer = -1
    us = vs = ws = []
else:
    tokens = data.split()
    us = list(map(int, tokens[2::3]))
    vs = list(map(int, tokens[3::3]))
    if m <= 8 * n and len(set(us).union(vs)) < n:
        # Some vertex sits on no edge at all: disconnected, and
        # there is no need to parse weights or sort anything.
        answer = -1
        ws = []
    else:
        answer = None
        ws = list(map(int, tokens[4::3]))

parent = list(range(n))
rank = bytearray(n)
total = 0
taken = 0
need = n - 1


def scan(edges):
    global total, taken
    par = parent
    rnk = rank
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if rnk[ru] < rnk[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            if rnk[ru] == rnk[rv]:
                rnk[ru] += 1
            total += w
            taken += 1
            if taken == need:
                return True
    return False


if answer is not None:
    pass
elif m > 8 * n:
    # Dense graph: bucket edges by weight bit length and sort each
    # bucket only when Kruskal reaches it. The tree is usually
    # complete long before the heaviest buckets need sorting.
    buckets = [[] for _ in range(63)]
    for w, u, v in zip(ws, us, vs):
        buckets[w.bit_length()].append((w, u, v))
    done = False
    for bucket in buckets:
        if bucket:
            bucket.sort()
            if scan(bucket):
                done = True
                break
    answer = total if done else -1
else:
    edges = list(zip(ws, us, vs))
    edges.sort()
    answer = total if scan(edges) else -1

out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open("/output/" + out_name, "w") as fh:
    fh.write(str(answer) + "\n")
