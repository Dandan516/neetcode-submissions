class Solution:
    def trap(self, height: List[int]) -> int:  
        total_volume = 0

        l = 0
        r = 1
        not_enclosed = []
        while r <= len(height)-1:
            if height[l] < height[r]:
                l += 1
                r += 1
            else:
                not_enclosed.append(height[r])
                r += 1
                if r <= len(height)-1 and height[l] <= height[r]:
                    for column in not_enclosed:
                        total_volume += height[l] - column
                    l = r
                    r = l + 1
                    not_enclosed = []

        remaining = [height[l]] + not_enclosed
        r = len(remaining)-1
        l = r - 1
        not_enclosed = []
        while l >= 0:
            if remaining[l] > remaining[r]:
                l -= 1
                r -= 1
            else:
                not_enclosed.append(remaining[l])
                l -= 1
                if remaining[l] >= remaining[r]:
                    for column in not_enclosed:
                        total_volume += remaining[r] - column
                    r = l
                    l = r - 1
                    not_enclosed = []
            
        return total_volume