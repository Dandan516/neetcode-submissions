from collections import Counter

class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = dict()
        for item in strs:
            item_count = frozenset(dict(Counter(item)).items())
            groups.setdefault(item_count, []).append(item)
        return list(groups.values())