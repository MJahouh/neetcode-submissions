class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre= [1]*len(nums)
        post= [1]*len(nums)
        pre[0]=nums[0]
        post[len(nums)-1]= nums[-1]
        for i in range(1, len(nums)):
            pre[i] = nums[i] * pre[i-1]

        for i in range(len(nums)-2, -1, -1):
            post[i] = nums[i] * post[i+1]
        
        res = [1]*len(nums)

        for i in range(len(res)):
            if i==0:
                res[i]=post[i+1]
            elif i==(len(res)-1):
                res[i]=pre[i-1]
            else:
                res[i]=pre[i-1] * post[i+1] 
        return res

