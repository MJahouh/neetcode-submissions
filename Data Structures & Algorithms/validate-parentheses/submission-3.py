class Solution:
    def isValid(self, s: str) -> bool:
        stack=[] 
        con={")":"(", "]":"[", "}":"{"}
        for i in range(len(s)):
            if s[i] in set(["[", "{", "("]):
                stack.append(s[i])
            elif stack and stack[-1]==con[s[i]]:
                stack.pop()
            else:
                return False
        return len(stack)==0







