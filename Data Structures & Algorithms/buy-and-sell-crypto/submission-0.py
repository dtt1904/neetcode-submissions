class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i=j=m=0
        while j<len(prices)-1:
            if prices[j]>=prices[i]:
                j += 1
                m = max(m, prices[j]-prices[i])
            if prices[i]>prices[j]:
                i+=1
        return m