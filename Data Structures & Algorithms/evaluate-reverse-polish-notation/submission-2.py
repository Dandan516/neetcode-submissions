class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operand_stack = []
        for token in tokens:
            if token in "+-*/":
                a = operand_stack.pop()
                b = operand_stack.pop()
                match token:
                    case "+":
                        operand_stack.append(b+a)
                    case "-":
                        operand_stack.append(b-a)
                    case "*":
                        operand_stack.append(b*a)
                    case "/":
                        operand_stack.append(int(b/a))
            else:
                operand_stack.append(int(token))
        return int(operand_stack[-1])
