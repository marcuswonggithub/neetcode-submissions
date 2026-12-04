class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        p=0
        c=1
        maxprof=0
        while(c<=len(prices)-1):
            if prices[c]>=prices[p]:
                profit=prices[c]-prices[p]
                maxprof=max(profit,maxprof)
            else:
                p=c
            c+=1

        return maxprof