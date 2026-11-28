from collections import defaultdict
from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        min_price = min(price for _, price in items)
        max_factor = max(factor for factor, _ in items)

        freq = [0] * (max_factor + 1)
        for factor, _ in items:
            freq[factor] += 1

        for f in range(1, max_factor + 1):
            if freq[f] > 0:
                for mult in range(2 * f, max_factor + 1, f):
                    freq[f] += freq[mult]


        boosted_by_price = defaultdict(int)
        for factor, price in items:
            gain = freq[factor] - 1
            if gain > 0 and price < 2 * min_price:
                boosted_by_price[price] += gain

        total = 0
        for price in sorted(boosted_by_price):
            count = boosted_by_price[price]
            buy = min(count, budget // price)
            total += 2 * buy
            budget -= buy * price

        total += budget // min_price
        return total