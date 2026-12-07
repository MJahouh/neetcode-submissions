class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for i in range(len(strs)):
            if self.checker(strs[i]) in hashmap:
                hashmap[self.checker(strs[i])].append(strs[i])
            else:
                hashmap[self.checker(strs[i])] = [strs[i]]
        res = []
        for key in hashmap:
            res.append(hashmap[key]) 
        return res


    def checker(self, s):
        hashmap = {}
        for i in range(len(s)):
            if s[i] in hashmap:
                hashmap[s[i]] +=1
            else:
                hashmap[s[i]]=1
        return tuple(sorted(hashmap.items()))