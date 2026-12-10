class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = defaultdict(int)
        res = []

        for num in nums:
            count[num] += 1
        
        freq = [[] for _ in range(len(nums) + 1)]

        for num in count:
            freq[count[num]].append(num)
        
        for f in freq[::-1]:
            for n in f:
                res.append(n)
                if len(res) == k:
                    return res
        



      
        