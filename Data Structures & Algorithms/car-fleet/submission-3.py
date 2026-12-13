class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        position_sorted = sorted([(pos, num) for num, pos in enumerate(position)], reverse=True)
        for pos, num in position_sorted:
            if not stack or (target-pos)/speed[num] > stack[-1]:
                stack.append((target-pos)/speed[num])
        return len(stack)
