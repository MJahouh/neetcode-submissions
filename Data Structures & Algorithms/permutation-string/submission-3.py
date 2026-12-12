class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:


        if len(s1) > len(s2):
            return False

        hashmap={}
        window = {}

        for c in s1:
            if c not in hashmap:
                hashmap[c]=1
            else:
                hashmap[c]+=1

        for x in range(len(s1)):
            if s2[x] not in window:
                window[s2[x]]=1
            else:
                window[s2[x]]+=1

        # CHANGE 2: Removed the +1
        for i in range(len(s2)-len(s1)):
            if window == hashmap:
                return True

            window[s2[i]]-=1

            if window[s2[i]] == 0:
                del window[s2[i]]

            if s2[i+len(s1)] not in window:
                window[s2[i+len(s1)]]=1
            else:
                window[s2[i+len(s1)]]+=1

        # CHANGE 3: Check the final window
        return window == hashmap