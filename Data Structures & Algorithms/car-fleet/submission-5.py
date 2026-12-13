from operator import itemgetter

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        position_sorted = sorted([(pos, num) for num, pos in enumerate(position)], key=itemgetter(0), reverse=True)
        for pos, num in position_sorted:
            time_to_finish = (target-pos)/speed[num]
            if not stack or time_to_finish > stack[-1]:
                stack.append(time_to_finish)
        return len(stack)
