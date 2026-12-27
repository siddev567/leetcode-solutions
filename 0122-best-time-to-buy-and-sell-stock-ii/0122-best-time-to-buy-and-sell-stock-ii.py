class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l , r = 0 ,1
        m = 0
        while r< len(prices):
            if prices[l]<prices[r]:
                profit = prices[r] - prices[l]
                m += profit
            l = r
            r +=1
        return m
