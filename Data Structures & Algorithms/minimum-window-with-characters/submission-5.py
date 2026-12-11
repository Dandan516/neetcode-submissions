from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t) or set(t) - set(s):
            return ""
        perm = Counter(t)
        best_l, best_r = 0, 0
        l = 0
        for r in range(0, len(s)):
            if s[r] in perm:
                perm[s[r]] -= 1
                if all(v <= 0 for v in perm.values()):
                    while l <= r:
                        if s[l] not in perm:
                            l += 1
                        elif perm[s[l]] < 0:
                            perm[s[l]] += 1
                            l += 1
                        else:
                            if best_l == 0 and best_r == 0 or r-l+1 < best_r-best_l:
                                best_l, best_r = l, r+1 
                            break
        return s[best_l:best_r]

        
