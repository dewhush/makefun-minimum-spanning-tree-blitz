import os


def main():
    # Mounts stand in for themselves in the environment: in the container
    # these are /input and /output; on the process driver they are host dirs.
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(in_dir + '/' + name, 'rb') as f:
        data = f.read()

    vals = list(map(int, data.split()))
    n = vals[0]
    if n == 1:
        answer = 0
    else:
        # Pack each edge as (w << 32) | (u << 16) | v so sorting ints orders
        # by weight first. n <= 50000, so u and v fit in 16 bits.
        edges = [(w << 32) | (u << 16) | v
                 for u, v, w in zip(vals[2::3], vals[3::3], vals[4::3])
                 if u != v]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        used = 0
        need = n - 1
        for e in edges:
            u = (e >> 16) & 65535
            v = e & 65535
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += e >> 32
                used += 1
                if used == need:
                    break
        answer = total if used == need else -1

    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith('.in') else name
    with open(out_dir + '/' + stem + '.out', 'w') as f:
        f.write(str(answer))
        f.write('\n')


main()
