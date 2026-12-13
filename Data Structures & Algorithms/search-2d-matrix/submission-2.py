class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        t = 0
        b = len(matrix)-1
        m = (t+b)//2
        if target < matrix[0][0] or target > matrix[len(matrix)-1][len(matrix[0])-1]:
            return False
        while t <= b:
            print(t, b)
            if target < matrix[m][0]:
                b = m-1
                m = (t+b)//2
            elif target > matrix[m][0]:
                t = m+1
                m = (t+b)//2
            else:
                return True
        row = m
        print(row)
            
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
                break
        return True if column != -1 else False
