class Solution:

    def encode(self, strs: List[str]) -> str:
        coded= ""
        for i in range(len(strs)):
            coded = coded + str(len(strs[i])) + "#" + strs[i]
        return coded

        

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        print(s)

        while i < len(s):
            
            j = i
            while s[j]!="#":
                j+=1
            length = int(s[i:j])
            res.append(str(s[j+1 : j+1+length]))
            i = j+1+length


        return res
