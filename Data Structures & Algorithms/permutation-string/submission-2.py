import string

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        perm = dict.fromkeys(string.ascii_lowercase, 0)
        for char in s1:
            perm[char] += 1
        window = dict.fromkeys(string.ascii_lowercase, 0)
        for i in range(len(s1)):
            window[s2[i]] += 1
        l, r = 0, len(s1)-1
        while r < len(s2):
            print(window)
            if perm == window:
                return True
            else:
                window[s2[l]] -= 1
                l += 1
                r += 1
                if r < len(s2):
                    window[s2[r]] += 1
        return False 