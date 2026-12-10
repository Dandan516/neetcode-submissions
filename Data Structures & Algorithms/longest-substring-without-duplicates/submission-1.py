class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        N = len(s)
        max_length = 0
        char_set = set()
        window = []
        for index, char in enumerate(s):
            if char not in char_set:
                char_set.add(char)
                window.append(char)
            else:
                max_length = max(len(window), max_length)
                while window[0] != char:
                    char_set.remove(window.pop(0))
                window.pop(0)
                window.append(char)
            # print(window)
        max_length = max(len(window), max_length)
        
        return max_length
            