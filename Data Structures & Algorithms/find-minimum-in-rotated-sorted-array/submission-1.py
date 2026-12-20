class Solution:
    def findMin(self, nums: List[int]) -> int:
        l=0
        r=len(nums)-1
        out = None

        while l<=r:
            m= (l+r)//2
            if out==None:
                out=nums[m]
            else:
                out = min(nums[m], out)
            print(out, l, r)
            if nums[m]<nums[r]:
                r = m-1
            elif nums[m]>nums[r]:
                l=m+1
            else:
                break
        return out