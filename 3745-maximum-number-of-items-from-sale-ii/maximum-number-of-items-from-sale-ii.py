from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # Step 1: Count occurrences of each factor
        max_factor = max(factor for factor, price in items)

        freq = [0] * (max_factor + 1)

        for factor, price in items:
            freq[factor] += 1

        # Step 2: Count all multiples of each factor
        for i in range(1, max_factor + 1):
            for j in range(i, max_factor + 1, i):
                freq[i] += 0 if j == i else freq[j]

        # Step 3: Find the cheapest item price
        items.sort(key=lambda x: x[1])
        min_price = items[0][1]

        ans = 0

        # Step 4: Buy profitable items first
        for factor, price in items:

            if price >= 2 * min_price:
                break

            free_count = freq[factor] - 1

            if free_count <= 0:
                continue

            take = min(free_count, budget // price)

            ans += take * 2
            budget -= take * price

        # Step 5: Spend remaining budget on cheapest items
        ans += budget // min_price

        return ans