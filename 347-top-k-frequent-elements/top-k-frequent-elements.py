class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = [[] for _ in range(len(nums)+1)]

        counts = defaultdict(int)

        res = []

        for num in nums:
            counts[num] += 1
        
        for num, count in counts.items():
            freq[count].append(num)
        
        for f in freq[::-1]:
            for num in f:
                res.append(num)
            if len(res) == k:
                return res

        