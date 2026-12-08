class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = lambda l, r: min(heights[l], heights[r])*(r-l)
        max_area = 0
        tallest = 0
        l, r = 0, len(heights)-1
        for i in range(1, len(heights)):
            if heights[i] > heights[tallest]:
                tallest = i
        for i in range(tallest-1, -1, -1):
            if area(i, tallest) > max_area:
                max_area = area(i, tallest)
                l = i
        for i in range(tallest+1, len(heights)):
            if area(tallest, i) > max_area:
                max_area = area(tallest, i)
                r = i
        #print(l, r)
        max_area = max(area(l, r), max_area)

        return max_area