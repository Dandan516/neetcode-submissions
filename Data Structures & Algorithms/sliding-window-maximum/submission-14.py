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
            l = -nums[r-k]
            window[-nums[r]] = window.get(-nums[r], 0) + 1
            window[-nums[r-k]] -= 1
            heap = set(heap)
            if window[l] == 0:
                del window[l]
                heap.discard(l)
            if -nums[r] not in heap:
                heap.add(-nums[r])
            heap = list(heap)    
            heapq.heapify(heap)
            res.append(-heap[0])
        return res
