class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        hashmap= {']':'[',')':'(','}':'{'}
        
        for i in range(len(s)):
            if s[i] in '{([':
                stack.append(s[i])


            elif s[i] in "]})":
                if stack and stack[-1]==hashmap[s[i]]:
                    stack.pop()
                else: 
                    return False

            # elif s[i]=="}":
            #     if stack and stack[-1]=="{":
            #         stack.pop()
            #     else:
            #         return False

            # elif  s[i]==")":
            #     if stack and stack[-1]=="(":
            #         stack.pop()
            #     else:
            #         return False
        
        return len(stack)==0




