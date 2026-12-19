import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
        for num, count in freq.items():
            buckets[count].append(num)
        result: list[int] = []
        for count in range(len(nums), 0, -1):
            for num in buckets[count]:
                result.append(num)
            if len(result) == k:
                return result
        return result
        # freq: dict[int,int] = {}
        # for num in nums:
        #     freq[num] = freq.get(num, 0) + 1
        # minHeap : list[tuple[int,int]] = []
        
        # for num, count in freq.items():
        #     heapq.heappush(minHeap, (count, num))
        #     if len(minHeap) > k:
        #         heapq.heappop(minHeap)
        # return [num for _, num in minHeap]
        