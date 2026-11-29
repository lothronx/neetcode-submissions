class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        res = ""
        num = 0

        for char in s:
            if char.isdigit():
                num = num * 10 + int(char)
            elif char == '[':
                stack.append((res, num))
                res = ''
                num = 0
            elif char ==']':
                prefix, mult = stack.pop()
                res = prefix + res * mult
            else:
                res += char
        return res
            

        