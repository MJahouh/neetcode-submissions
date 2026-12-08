class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        check = set(nums)
        res = 0
        for i in check:
            if (i-1) in check:
                continue
            if i-1 not in check:
                counter = 1
                while i+counter in check:
                    counter+=1
                if counter > res:
                    res= counter
        return res