import heapq
from collections import Counter

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        window = Counter([-nums[i] for i in range(k)])
        heap = list(window.keys())
        heapq.heapify(heap)
        res.append(-heap[0])
        for r in range(k, len(nums)):
            window[-nums[r]] = window.get(-nums[r], 0) + 1
            window[-nums[r-k]] -= 1
            prev = -nums[r-k]
            if window[-nums[r-k]] == 0:
                del window[-nums[r-k]]
            if -nums[r] < heap[0] or prev == heap[0]:
                heap = list(window.keys())
                heapq.heapify(heap)
            res.append(-heap[0])
        return res
