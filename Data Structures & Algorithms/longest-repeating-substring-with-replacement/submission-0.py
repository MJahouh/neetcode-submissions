class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hashmap = {}
        maxi=0
        l = 0
        out = 0
        for i in range(len(s)):
            if s[i] not in hashmap:
                hashmap[s[i]]=1
                maxi=max(hashmap[s[i]], maxi)
            else:
                hashmap[s[i]]+=1
                maxi=max(hashmap[s[i]], maxi)
            if (i-l)+1 - maxi > k:
                out=max(out, maxi)
                hashmap[s[l]]-=1
                l+=1
            else:
                out=max(out, i-l+1)

        return out


            
