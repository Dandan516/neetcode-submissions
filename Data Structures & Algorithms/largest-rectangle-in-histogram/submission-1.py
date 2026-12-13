class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        N = len(heights)

        max_stack = []
        r = [N-1] * N
        for i in range(N):
            while max_stack and heights[i] < heights[max_stack[-1]]:
                past_index = max_stack.pop()
                r[past_index] = i-1
            if not max_stack or heights[i] >= heights[max_stack[-1]]:
                max_stack.append(i)

        max_stack = []
        l = [0] * N
        for i in range(N-1, -1, -1):
            while max_stack and heights[i] < heights[max_stack[-1]]:
                past_index = max_stack.pop()
                l[past_index] = i+1
            if not max_stack or heights[i] >= heights[max_stack[-1]]:
                max_stack.append(i)

        max_area = 0
        for i in range(N):
            max_area = max((r[i]-l[i]+1)*heights[i], max_area)

        return max_area
