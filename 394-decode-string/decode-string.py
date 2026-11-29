class Solution:
    def decodeString(self, s: str) -> str:
        stack = []

        for i, char in enumerate(s):
            if char != ']':
                stack.append(char)
            else:
                curr_str = ''
                while stack[-1] != '[':
                    curr_str = stack.pop() + curr_str
                stack.pop()

                curr_num = ''
                while stack and stack[-1].isdigit():
                    curr_num = stack.pop() + curr_num
                curr_num = int(curr_num)
                curr_str = curr_str * curr_num
                stack.append(curr_str)

        return "".join(stack)
            

        