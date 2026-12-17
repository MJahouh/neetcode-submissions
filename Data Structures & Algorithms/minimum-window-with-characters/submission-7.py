class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if len(t)>len(s):
            return ""

        base = Counter()
        window = Counter()
        l=0
        res= None
        have = 0
        need = 0
        # initialize the base case
        for i in range(len(t)):
            base[t[i]] += 1
            window[s[i]] += 1
        
        need= len(base)
        if window == base:
            res=[l, len(t)-1]
            have = len(base)
        else: 
            for x in base:
                if window[x] >= base[x]:
                    have +=1


        for i in range(len(t), len(s)):
            if s[i] not in window:
                window[s[i]]=1
                if window[s[i]]>=base[s[i]] and s[i] in base:
                    have+=1
            else:
                window[s[i]]+=1
                if window[s[i]]==base[s[i]]:
                    have+=1

            while have == need:
                if res is None:
                    res=[l, i]
                elif i-l+1 < res[1]-res[0]+1:
                    res=[l, i]
                
                if window[s[l]]==base[s[l]]:
                    have-=1
                
                window[s[l]]-=1
                l+=1



        return s[res[0]:res[1]+1] if res is not None else ""
                