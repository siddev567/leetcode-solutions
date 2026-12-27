class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        left = 0
        right = 1
        m = 0
        while right < len(prices):
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]
                m = max(profit,m)
            else:
                left = right
            right +=1
        return m

        