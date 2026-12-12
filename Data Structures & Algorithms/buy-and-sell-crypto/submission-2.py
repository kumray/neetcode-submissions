class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        y= 0 #brute force
        for i in range(len(prices)-1):
            for j in range(i+1, len(prices)):
                if prices[j]-prices[i]> y:
                    y= prices[j]-prices[i]
        return y
        