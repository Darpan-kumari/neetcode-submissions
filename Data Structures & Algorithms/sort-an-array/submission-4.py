class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)

        def shift_down(arr: List[int], start: int, heap_size: int) -> None:
            root = start
            while True:
                left = 2*root+1
                right = left +1
                largest = root
                if left < heap_size and  arr[left] > arr[largest]:
                    largest = left
                if right < heap_size and arr[right]> arr[largest]:
                    largest = right
                if largest == root:
                    break
                arr[root], arr[largest] = arr[largest], arr[root]
                root = largest   

        for i in range(n//2 - 1, -1, -1):
            shift_down(nums, i, n)
        for end in range(n-1, -1, -1):
            nums[0], nums[end] = nums[end], nums[0]
            shift_down(nums, 0, end)
        return nums



        