class Solution:
    def _math(self, numLeft:str, numRight: str, op: str) -> int:
        res = None
        numLeft = int(numLeft)
        numRight = int(numRight)
        if op == "+":
            res = numLeft + numRight
        elif op == "-":
            res = numLeft - numRight
        elif op == "*":
            res = numLeft * numRight
        else:
            res = int(numLeft / numRight)
        return str(res)

    def evalRPN(self, tokens: list[str]) -> int:
        op = ["+", "-", "*", "/"]
        stack = []
        
        for token in tokens:
            if token not in op:
                stack.append(token)
            else:
                numRight = stack.pop()
                numLeft = stack.pop()
                operator = token
                res = self._math(numLeft, numRight, operator)
                stack.append(res)
        
        return int(stack[0])



        