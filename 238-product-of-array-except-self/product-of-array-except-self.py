class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        length = len(nums)
        prefix = [1] * length
        suffix = [1] * length
        res = []

        for i in range(length - 1):
            prefix[i + 1] = prefix[i] * nums[i]
        
        for i in range(length - 1, 0, -1):
            suffix[i - 1] = suffix[i] * nums[i]
        
        for i in range(length):
            res.append(prefix[i] * suffix[i])
        
        return res



        