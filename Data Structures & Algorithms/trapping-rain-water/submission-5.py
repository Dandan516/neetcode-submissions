class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) < 3:
            return 0
        l, r = 0, 1
        total_volume = 0
        not_enclosed = []
        N = len(height)-1
        while r <= N:
            if height[l] < height[r]:
                l += 1
                r += 1
            else:
                not_enclosed.append(height[r])
                r += 1
                if r <= N and height[l] <= height[r]:
                    for column in not_enclosed:
                        total_volume += height[l] - column
                    l = r
                    r = l + 1
                    not_enclosed = []

        remaining = [height[l]] + not_enclosed
        not_enclosed = []
        
        r = len(remaining)-1
        l = r - 1
        while l >= 0:
            
            if remaining[l] > remaining[r]:
                l -= 1
                r -= 1
            else:
                # print(l, r, not_enclosed)
                not_enclosed.append(remaining[l])
                l -= 1
                if remaining[l] >= remaining[r]:
                    for column in not_enclosed:
                        total_volume += remaining[r] - column
                    r = l
                    l = r - 1
                    not_enclosed = []
            
        return total_volume