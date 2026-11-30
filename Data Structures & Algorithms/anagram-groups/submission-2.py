from collections import Counter

class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = dict()
        for word in strs:
            counts = dict()
            for char in word:
                counts[char] = counts.get(char, 0) + 1
            item_count = frozenset(counts.items())
            groups.setdefault(item_count, []).append(word)
        return list(groups.values())