class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        track = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[track] = nums[i]
                track += 1
        return track
        