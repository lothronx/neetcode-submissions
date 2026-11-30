class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        op = ['+', '-', '*', '/']
        stack = []

        for char in tokens:
            if char not in op:
                stack.append(char)
            else:
                numRight = int(stack.pop())
                numLeft = int(stack.pop())
                if char == '+':
                    stack.append(numLeft + numRight)
                elif char == '-':
                    stack.append(numLeft - numRight)
                elif char == '*':
                    stack.append(numLeft * numRight)
                else:
                    stack.append(int(numLeft / numRight))

        return int(stack[-1])

        