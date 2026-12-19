import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq: dict[int,int] = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        minHeap : list[tuple[int,int]] = []
        
        for num, count in freq.items():
            heapq.heappush(minHeap, (count, num))
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        return [num for _, num in minHeap]
        