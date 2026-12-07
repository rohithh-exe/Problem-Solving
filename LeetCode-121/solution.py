class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        minimum = prices[0]
        for i in range(1,len(prices)):
            if prices[i] < minimum:
                minimum = prices[i]
            current_profit = prices[i] - minimum
            if current_profit > max_profit:
                max_profit = current_profit
        return max_profit

    

