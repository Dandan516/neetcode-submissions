class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char in "({[":
                stack.append(char)
            else:
                top = ""
                if len(stack) > 0:
                    top = stack.pop()
                if (
                    char == ")" and top != "(" or 
                    char == "]" and top != "[" or 
                    char == "}" and top != "{"
                ):
                    return False
        return not stack