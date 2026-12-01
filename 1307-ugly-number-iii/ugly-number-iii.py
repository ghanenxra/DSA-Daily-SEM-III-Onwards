import math


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return x * y // math.gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count_ugly(x: int) -> int:
            return (
                x // a
                + x // b
                + x // c
                - x // ab
                - x // bc
                - x // ac
                + x // abc
            )

        hi = min(abc, 2 * 10**9)
        per_cycle = count_ugly(hi)

        if abc <= 2 * 10**9 and n > per_cycle:
            cycles, rem = divmod(n - 1, per_cycle)
            target = rem + 1
            base = cycles * abc
        else:
            target = n
            base = 0
            hi = 2 * 10**9

        lo = 1
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if count_ugly(mid) >= target:
                hi = mid
            else:
                lo = mid + 1

        return base + lo