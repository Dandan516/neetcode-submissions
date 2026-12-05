import heapq

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        unique_nums = list(set(nums))
        heapq.heapify(unique_nums)
        longest = 1
        current = 1
        while len(unique_nums) > 1:
            previous = heapq.heappop(unique_nums)
            if unique_nums[0] == previous + 1:
                current += 1
            else:
                longest = max(longest, current)
                current = 1
        else:
            longest = max(longest, current)

        return longest