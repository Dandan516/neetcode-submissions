class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t) or set(t) - set(s):
            return ""
        perm = {}
        for char in t:
            perm[char] = perm.setdefault(char, 0) + 1

        res = ""
        l = 0
        for r in range(0, len(s)):
            if s[r] in perm:
                perm[s[r]] -= 1
                # print(perm)
                if all(v <= 0 for v in perm.values()):
                    while l <= r:
                        if s[l] not in perm:
                            l += 1
                        elif perm[s[l]] < 0:
                            perm[s[l]] += 1
                            l += 1
                        else:
                            # print(s[l:r+1])
                            if res == "" or len(res) > r-l+1:
                                res = s[l:r+1]
                            break
        return res

        
