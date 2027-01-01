class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res:list[list[int]] = []
        n = len(nums)
        quad = []
        def ksum(k:int, target: int, start:int):
            if k != 2:
                for i in range(start, n - k + 1):
                    if i>start and nums[i] == nums[i-1]:
                        continue
                    quad.append(nums[i])
                    ksum(k - 1, target - nums[i], i + 1)
                    quad.pop()
                return
            l, r = start, n-1
            while l < r:
                if nums[l] + nums[r] > target:
                    r -= 1
                elif nums[l] + nums[r] < target:
                    l += 1
                else:
                    res.append(quad +[nums[l], nums[r]])
                    l+=1
                    r-=1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1
        ksum(4, target, 0)
        return res