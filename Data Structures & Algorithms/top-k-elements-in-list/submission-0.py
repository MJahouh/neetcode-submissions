class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        res = [0]*k
        hashmap={}

        for i in nums:
            if i in hashmap:
                hashmap[i] +=1
            else:
                hashmap[i]=1
        sols = sorted(hashmap, key=hashmap.get, reverse=True)
        for i in range(len(res)):
            res[i]=sols[i]
        return res