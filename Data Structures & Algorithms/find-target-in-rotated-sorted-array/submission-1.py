class Solution:
    def search(self, nums: List[int], target: int) -> int:
        N = len(nums)
        l = 0
        r = N - 1
        if nums[l] < nums[r]:
            k = 0
        else:
            while r - l >= 2:
                m = (l+r)//2
                if nums[m] > nums[r]:
                    l = m
                else:
                    r = m
            k = r

        l = 0
        r = N - 1
        while l <= r:
            m = (l+r)//2
            if target < nums[(m + k) % N]:
                r = m - 1
            elif target > nums[(m + k) % N]:
                l = m + 1
            else:
                return (m + k) % N
        return -1