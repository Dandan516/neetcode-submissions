import heapq

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        heapq.heapify(nums)
        longest = 1
        streak = 1
        previous = heapq.heappop(nums)
        while len(nums): 
            if nums[0] == previous + 1:
                streak += 1
            elif nums[0] == previous:
                pass
            else:
                if streak > longest:
                    longest = streak
                streak = 1
            previous = heapq.heappop(nums)
        else:
            if streak > longest:
                longest = streak
                
        return longest