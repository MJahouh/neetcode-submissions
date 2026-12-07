class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if self.checker(s) == self.checker(t):
            return True
        return False
    
    def checker(self, s):
        hashmap = {}
        for i in range(len(s)):
            if s[i] in hashmap:
                hashmap[s[i]] += 1
            else:
                hashmap[s[i]] = 1
        return hashmap
