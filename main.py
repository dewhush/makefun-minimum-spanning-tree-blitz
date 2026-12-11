import os


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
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

    os.makedirs('/output', exist_ok=True)
    stem = name[:-3] if name.endswith('.in') else name
    with open('/output/' + stem + '.out', 'w') as f:
        f.write(str(answer))
        f.write('\n')


main()
