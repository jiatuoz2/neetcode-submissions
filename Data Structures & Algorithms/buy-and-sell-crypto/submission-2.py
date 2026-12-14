class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        minimum = prices[0]
        for i in range(1, len(prices)):
            max_profit = max(max_profit, prices[i] - minimum)
            minimum = min(minimum, prices[i])
        
        maximum = prices[len(prices) - 1]
        for i in range(0, len(prices) - 1, -1):
            max_profit = max(max_profit, maximum - prices[i])
            maximum = max(maximum, prices[i])

        return max_profit