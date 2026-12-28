class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        q = deque([])
        length = 0
        res = 0
        for char in s:
            while char in q:
                q.popleft()
                length -= 1
            q.append(char)
            length += 1
            res = max(res, length)
        return res


        