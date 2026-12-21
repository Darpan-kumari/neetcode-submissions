class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = 1
        res = [0] * n
        suffix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        for i in range(n-1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
        return res
        # n = len(nums)
        # prefix = [1]*len(nums)
        # # pre = 1
        # for i in range(1,n):
        #     prefix[i] = prefix[i-1]* nums[i-1] # [1,1,2,8]
        # res = [1]* len(nums)
        # suf = 1
        # for i in range(n - 1, -1, -1):
        #     res[i] = suf * prefix[i] #[24,12,8]
        #     suf *= nums[i] 
        # for i in range(len(nums) - 2, -1, -1):
        #     suffix[i] = suffix[i+1] * nums[i+1] # [48,24,6,1]
        # res = [1]*len(nums)
        # for i in range(len(nums)):
        #     res[i] = prefix[i] * suffix[i]
        return res