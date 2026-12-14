class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        m = (l+r)//2
        while l <= r:
            i = sum(math.ceil(i/(m)) for i in piles)
            j = sum(math.ceil(i/(m+1)) for i in piles)
            if i <= h and j > h:
                break
            elif i > h:
                l = m+1
                m = (l+r)//2
            elif j <= h:
                r = m-1
                m = (l+r)//2
        return m+1
