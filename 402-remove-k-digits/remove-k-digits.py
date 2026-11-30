class Solution:
    def removeKdigits(self, num: str, k: int) -> str:

        stack = []
        
        for digit in num:
            while stack and digit < stack[-1] and k > 0:
                k -= 1
                stack.pop()
            stack.append(digit)
        
        while k > 0:
            stack.pop()
            k -= 1
        
        res = ''.join(stack).lstrip("0") if stack else ''
   
        return res or '0'

        