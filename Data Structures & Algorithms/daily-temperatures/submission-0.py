class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for curr_day, temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                past_day = stack.pop()
                res[past_day] = curr_day - past_day
            stack.append(curr_day)
        return res
