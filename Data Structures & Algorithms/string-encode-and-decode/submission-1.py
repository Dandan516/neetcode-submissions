class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded += f"{len(word):03d}"
        encoded += "/"
        for word in strs:
            encoded += word
        
        return encoded

    def decode(self, s: str) -> List[str]:
        word_length = []
        pointer = 0
        while s[pointer] != "/":
            word_length.append(int(s[pointer] + s[pointer+1] + s[pointer+2]))
            pointer += 3
        pointer += 1
        strs = []
        for i in range(len(word_length)):
            strs.append(s[pointer:pointer+word_length[i]])
            pointer += word_length[i]

        return strs

