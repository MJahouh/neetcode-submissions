class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r= len(s)-1

        while l < r:
            print(s[l], s[r])
            while l < r and not s[l].isalnum():
                l+=1

            while l < r and not s[r].isalnum():
                r-=1


            if s[l].lower() != s[r].lower():
                print(s[l], s[r])
                return False

            l +=1
            r -=1


        return True





        # s = "".join(c for c in s if c.isalnum()).lower()
        # if s[::-1]==s:
        #     return True
        # else:
        #     return False