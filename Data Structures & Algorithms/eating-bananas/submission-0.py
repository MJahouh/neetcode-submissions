class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l= 1
        r= max(piles)
        res = max(piles)
        while l<=r:
            m = (l+r)//2
            hrs = 0
            for i in range(len(piles)):
                hrs += math.ceil(piles[i]/m)
            if hrs <= h:
                res = m
                r=m-1
            else:
                l=m+1
            
        return res

