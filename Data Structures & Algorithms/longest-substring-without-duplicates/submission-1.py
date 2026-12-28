class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        l = 0
        res = 0
        for r, char in enumerate(s):
            if char in seen:
                l = max(l, seen[char] + 1)
            seen[char] = r
            res = max(res, r - l + 1)
        return res


        