from collections import Counter

class Solution:
    
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = Counter(s)
        t_count = Counter(t)
        return s_count == t_count

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = dict()
        for item in strs:
            item_count = frozenset(dict(Counter(item)).items())
            groups.setdefault(item_count, []).append(item)
        return list(groups.values())