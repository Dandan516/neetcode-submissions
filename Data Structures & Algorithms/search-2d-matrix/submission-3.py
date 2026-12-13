class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix)-1
        m = (l+r)//2
        if target < matrix[0][0] or target > matrix[len(matrix)-1][len(matrix[0])-1]:
            return False
        while l <= r:
            if target < matrix[m][0]:
                r = m-1
                m = (l+r)//2
            elif target > matrix[m][0]:
                l = m+1
                m = (l+r)//2
            else:
                return True
        row = m

        l = 0
        r = len(matrix[0])-1
        m = (l+r)//2
        column = -1
        while l <= r:
            if target < matrix[row][m]:
                r = m-1
                m = (l+r)//2
            elif target > matrix[row][m]:
                l = m+1
                m = (l+r)//2
            else:
                column = m
                return True
        return True if column != -1 else False
