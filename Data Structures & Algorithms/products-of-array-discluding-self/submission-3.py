class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [nums[0]]
        postfix = [nums[len(nums)-1]] 

        for i in range(1, len(nums)):
            prefix.append(nums[i]*prefix[i-1])

        for j in range(len(nums)-2, -1, -1):
            # postfix.append(nums[j]*postfix[j-1])
            postfix.append(nums[j]*postfix[len(nums)-2-j])
        
        postfix =postfix[::-1]
        res = []
        res.append(postfix[1])
        for i in range(1, len(nums)-1):
            app = prefix[i-1]*postfix[i+1]
            res.append(app)
        res.append(prefix[len(prefix)-2])
        
        return res




