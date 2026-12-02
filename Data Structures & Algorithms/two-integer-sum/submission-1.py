class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_dict = {}
        # for i in range(0, len(nums)):
        #     if target - nums[i] in index_dict:
        #         return [index_dict[target - nums[i]], i]
        #     index_dict[nums[i]] = i
        # return []
        for i, num in enumerate(nums):
            other = target - num
            if other in index_dict:
                return [index_dict[other], i]
            index_dict[num] = i
        return []