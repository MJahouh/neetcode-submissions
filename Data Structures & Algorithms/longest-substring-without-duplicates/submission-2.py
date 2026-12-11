class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0 
        res = 0
        check = set()
        out= 0

        for i in range(len(s)):
            if s[i] not in check:
                check.add(s[i])
                res+=1
                out = max(res, out)
            else:
                while s[i] in check:
                    check.remove(s[l])
                    l+=1
                    res-=1
                check.add(s[i])
                res+=1
        return out
