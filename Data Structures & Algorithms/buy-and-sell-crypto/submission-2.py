class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        mini=prices[0]
        maxi = 0
        res=0
        for i in range(0, len(prices)):
            if prices[i]<mini:
                mini = prices[i]
                maxi = 0
            if prices[i]>mini:
                maxi = max(maxi, prices[i]-mini)
                res = max(res, maxi)

            print("mini:", mini,"maxi:", maxi,"prices:", prices[i])

        return res
