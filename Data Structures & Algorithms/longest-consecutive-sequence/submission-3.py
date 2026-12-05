import heapq

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums_set = set(nums)
        unique_nums = list(nums_set)
        heapq.heapify(unique_nums)
        longest_length = 1
        current_length = 1
        while len(unique_nums) > 1:
            previous = heapq.heappop(unique_nums)
            if unique_nums[0] == previous + 1:
                current_length += 1
            else:
                if current_length > longest_length:
                    longest_length = current_length
                current_length = 1
        else:
            if current_length > longest_length:
                longest_length = current_length

        return longest_length