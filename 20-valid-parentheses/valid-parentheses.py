class Solution:
    def isValid(self, s: str) -> bool:
        pair = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        stack = []

        for char in s:
            if char not in pair:
                stack.append(char)
            else:
                if not stack:
                    return False
                cand = stack.pop()
                if cand != pair[char]:
                    return False
        
        return not stack