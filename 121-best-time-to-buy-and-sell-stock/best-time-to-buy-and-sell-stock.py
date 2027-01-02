class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minimum=prices[0]
        profit=0

        for p in prices:
            minimum=min(minimum,p)
            profit=max(profit, p-minimum)
        return profit