# Exact set cover, branch on rarest uncovered element with memoised masks.
import sys
sys.setrecursionlimit(10000)

def solve_one(U, sets):
    full = (1 << U) - 1
    # drop empty and dominated sets (subset of another)
    sets = [s for s in sets if s]
    sets.sort(key=lambda s: -bin(s).count('1'))
    keep = []
    for s in sets:
        if not any(s | k == k for k in keep):
            keep.append(s)
    sets = keep
    union = 0
    for s in sets:
        union |= s
    if union != full:
        return -1
    by_elem = [[] for _ in range(U)]
    for s in sets:
        m = s
        while m:
            b = m & -m
            by_elem[b.bit_length() - 1].append(s)
            m ^= b
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def f(mask):
        if mask == 0:
            return 0
        # branch on uncovered element with fewest covering sets
        best_elem, best_list = -1, None
        m = mask
        while m:
            b = m & -m
            e = b.bit_length() - 1
            lst = by_elem[e]
            if best_list is None or len(lst) < len(best_list):
                best_elem, best_list = e, lst
                if len(lst) <= 1:
                    break
            m ^= b
        ans = 10 ** 9
        # try sets covering most of mask first
        for s in sorted(best_list, key=lambda s: -bin(s & mask).count('1')):
            v = 1 + f(mask & ~s)
            if v < ans:
                ans = v
                if ans == 1:
                    break
        return ans

    return f(full)

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    T = next(it)
    out = []
    for _ in range(T):
        U = next(it); M = next(it)
        sets = []
        for _ in range(M):
            k = next(it)
            mask = 0
            for _ in range(k):
                mask |= 1 << next(it)
            sets.append(mask)
        out.append(str(solve_one(U, sets)))
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()
