from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # prereq_mask[v] = bitmask of all nodes u that must come before v
        prereq_mask = [0] * n
        for u, v in edges:
            prereq_mask[v] |= 1 << u

        size = 1 << n
        NEG_INF = -10**18
        dp = [NEG_INF] * size
        dp[0] = 0

        for mask in range(size):
            cur = dp[mask]
            if cur == NEG_INF:
                continue
            pos = mask.bit_count() + 1
            for v in range(n):
                bit = 1 << v
                if (mask & bit) == 0 and (mask & prereq_mask[v]) == prereq_mask[v]:
                    nxt = mask | bit
                    candidate = cur + score[v] * pos
                    if candidate > dp[nxt]:
                        dp[nxt] = candidate

        return dp[size - 1]