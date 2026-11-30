class Solution:
    def customSortString(self, order: str, s: str) -> str:
        char_count = {char: 0 for char in order}
        res = ''
        not_seen = ''

        for char in s:
            if char in char_count:
                char_count[char] += 1
            else:
                not_seen += char

        for char, count in char_count.items():
            res += char * count
        
        res += not_seen

        return res


