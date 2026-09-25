class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_price = float('inf')
        for i, val in enumerate(prices):
            if val < min_price:
                min_price = val
                j = i + 1
                while j < len(prices):
                    max_profit = max(prices[j] - min_price, max_profit)
                    j += 1
        return max_profit
        