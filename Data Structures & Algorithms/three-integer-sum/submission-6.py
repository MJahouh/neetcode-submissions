class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        hashmap = {}

        for i in range(len(nums)):
            hashmap[nums[i]] = i
        res=[]
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if -(nums[i]+nums[j]) in hashmap and hashmap[-(nums[i]+nums[j])]!=i and hashmap[-(nums[i]+nums[j])]!=j:
                    t = sorted([nums[i], nums[j], -(nums[i]+nums[j])])
                    if t not in res:
                        res.append(t)

        return res

