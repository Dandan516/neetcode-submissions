class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        m = (l+r)//2
        while l <= r:
            if sum(math.ceil(i/(m)) for i in piles) > h:
                l = m+1
                m = (l+r)//2
            elif sum(math.ceil(i/(m+1)) for i in piles) <= h:
                r = m-1
                m = (l+r)//2
            else:
                break
        return m+1