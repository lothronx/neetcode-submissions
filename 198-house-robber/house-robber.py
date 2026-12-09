class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        total = [0] * len(nums)

        total[0] = nums[0]
        total[1] = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            total[i] = max(total[i-1], total[i-2] + nums[i])
        
        return total[-1]
        