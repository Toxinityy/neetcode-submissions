class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        i, j = 0,1
        while j < len(prices):
            if prices[i] >= prices[j]:
                i = j

            profit = prices[j] - prices[i]
            
            if profit > max_profit:
                max_profit = profit
            
            j += 1

        return max_profit