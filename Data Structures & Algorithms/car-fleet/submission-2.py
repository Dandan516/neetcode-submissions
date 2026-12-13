class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        position_sorted = dict(sorted({pos: num for num, pos in enumerate(position)}.items(), reverse=True))
        # print(position_sorted)
        for pos, num in position_sorted.items():
            # print({num: (pos, speed[num])}, (target-pos)/speed[num])
            if not stack or (target-pos)/speed[num] > stack[-1]:
                stack.append((target-pos)/speed[num])
        return len(stack)
