class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            curr_value = nums[mid]

            if curr_value == target:
                return mid

            if curr_value >= nums[l]:
                if nums[l] <= target < curr_value:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if curr_value < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

        return -1
                
                
                




