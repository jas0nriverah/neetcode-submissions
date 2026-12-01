class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) < 2:
            return 0 
        min_price = prices[0]

        max_profit = 0 

        for price in prices[1:]:

            profit_today = price - min_price

            max_profit = max(max_profit,profit_today)

            min_price = min(min_price,price)

        return max_profit
prices = [10,1,5,6,7,1]
        