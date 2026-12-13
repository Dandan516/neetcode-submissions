class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        sorted_by_position = sorted(zip(position, speed), reverse=True)
        for d, s in sorted_by_position:
            if not stack or (target-d)/s > stack[-1]:
                stack.append((target-d)/s)
        return len(stack)
