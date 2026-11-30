class Solution:
    def isValid(self, s: str) -> bool:
        pt = {
            ']': '[',
            '}': '{',
            ')': '('
        }

        stack =[]

        for char in s:
            if char in pt:
                if not stack or stack.pop() != pt[char]:
                    return False
            else:
                stack.append(char)
        
        return not stack
