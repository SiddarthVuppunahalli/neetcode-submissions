class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if len(prices) < 2:
            return 0

        buy = prices[0]
        sell = prices[1]

        profit = sell - buy

        for i in range(1, len(prices)):
            if prices[i] > sell:
                sell = prices[i]
            if prices[i] < buy and i < len(prices) - 1:
                buy = prices[i]
                sell = prices[i + 1]
        

            if sell - buy > profit:
                profit = sell - buy


        if profit > 0:
            return profit
        else:
            return 0