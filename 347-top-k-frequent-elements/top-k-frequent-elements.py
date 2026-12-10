class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        res = []
        for n, c in Counter(nums).most_common(k):
            res.append(n)

        return res
        