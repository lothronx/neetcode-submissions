class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        
        l = 0
        r = len(height) - 1

        left_max = height[l]
        right_max = height[r]

        while l < r:
            if left_max <= right_max:
                res += left_max - height[l]
                l += 1
                left_max = max(left_max, height[l])
            else:
                res += right_max - height[r]
                r -= 1
                right_max = max(right_max, height[r])
        
        return res

            




        