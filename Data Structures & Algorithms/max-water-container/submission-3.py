class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        tallest = 0
        l, r = 0, len(heights)-1
        for i in range(1, len(heights)):
            if heights[i] > heights[tallest]:
                tallest = i
        for i in range(tallest-1, -1, -1):
            if heights[i]*(tallest-i) > max_area:
                max_area = heights[i]*(tallest-i)
                l = i
        for i in range(tallest+1, len(heights)):
            if heights[i]*(i-tallest) > max_area:
                max_area = heights[i]*(i-tallest)
                r = i
        max_area = max(min(heights[l], heights[r])*(r-l), max_area)

        return max_area