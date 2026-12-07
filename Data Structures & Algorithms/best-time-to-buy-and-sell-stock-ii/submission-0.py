class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0

        for i in range(0, len(prices) - 1):
            j = i + 1
            if prices[j] > prices[i]:
                profit += (prices[j] - prices[i])

        return profit
