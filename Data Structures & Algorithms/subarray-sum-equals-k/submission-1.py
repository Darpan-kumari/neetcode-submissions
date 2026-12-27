class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = 0
        prefix_count = defaultdict(int)
        prefix_count[0] = 1
        count = 0
        for num in nums:
            prefix += num
            count += prefix_count[prefix - k]
            prefix_count[prefix] += 1
        return count