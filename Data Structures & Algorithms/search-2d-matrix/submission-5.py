class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix)*len(matrix[0])-1
        m = (l+r)//2
        while l <= r:
            print(m // len(matrix[0]), m % len(matrix[0]))
            if target < matrix[m // len(matrix[0])][m % len(matrix[0])]:
                r = m-1
                m = (l+r)//2
            elif target > matrix[m // len(matrix[0])][m % len(matrix[0])]:
                l = m+1
                m = (l+r)//2
            else:
                return True
        return False
