class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) < 3:
            return 0
        l, r = 0, 1
        total_volume = 0
        not_enclosed = []
        end = len(height)-1
        while height[end-1] >= height[end]:
            end -= 1
        print(end)
        while r <= end:
            if height[l] < height[r]:
                l += 1
                r += 1
            else:
                not_enclosed.append(height[r])
                r += 1
                if r <= end and height[l] <= height[r]:
                    for column in not_enclosed:
                        total_volume += height[l] - column
                    l = r
                    r = l + 1
                    not_enclosed = []
        if not_enclosed:
            print(l, r, total_volume)
            total_volume += self.trap(not_enclosed[::-1] + [height[l]])

        return total_volume