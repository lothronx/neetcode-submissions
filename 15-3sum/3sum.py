class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = set()

        nums.sort()

        for i, num in enumerate(nums):
            diff = 0 - num
            l = i + 1
            r = len(nums) - 1
            while l < r:
                if nums[l] + nums[r] == diff:
                    res.add((num, nums[l], nums[r]))
                    l += 1
                    r -= 1
                elif nums[l] + nums[r] > diff:
                    r -= 1
                else:
                    l += 1
        
        return list(res)


        