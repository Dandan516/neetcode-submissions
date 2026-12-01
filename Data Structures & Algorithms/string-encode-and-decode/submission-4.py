class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for word in strs:
            parts.append(f"{len(word):03d}")
        parts.append("/") 
        parts.append("".join(strs))
        
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        word_length = []
        pointer = 0
        while s[pointer] != "/":
            word_length.append(int(s[pointer:pointer+3]))
            pointer += 3
        pointer += 1
        strs = []
        for item in word_length:
            strs.append(s[pointer:pointer+item])
            pointer += item

        return strs

