class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        N = len(prices)
        if N == 1:
            return 0
        max_profit = 0
        buy = 0
        for sell in range(1, N):
            profit = prices[sell] - prices[buy]
            print(buy, sell)
            if profit >= 0:
                max_profit = max(profit, max_profit)
            else:
                if prices[sell] < prices[buy]:
                    buy = sell
                else:
                    buy = sell-1

        return max_profit