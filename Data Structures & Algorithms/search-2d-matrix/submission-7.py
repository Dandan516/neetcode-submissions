class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix[0])
        l = 0
        r = len(matrix)*n-1
        m = (l+r)//2
        while l <= r:
            if target < matrix[m // n][m % n]:
                r = m-1
                m = (l+r)//2
            elif target > matrix[m // n][m % n]:
                l = m+1
                m = (l+r)//2
            else:
                return True
        return False
