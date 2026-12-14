class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = 1
        while sum(math.ceil(i/k) for i in piles) > h:
            k *= 2
        if k == 1:
            return 1
        l = k//2
        r = k
        m = (l+r)//2
            
        while l <= r:
            print(m)
            i = sum(math.ceil(i/(m)) for i in piles)
            j = sum(math.ceil(i/(m+1)) for i in piles)
            if i <= h and j > h:
                return m+1
            elif i > h:
                l = m+1
                m = (l+r)//2
            elif j <= h:
                r = m-1
                m = (l+r)//2
        return m+1
