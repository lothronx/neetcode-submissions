class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        def daysNeeded(max_load: int) -> int:
            days_needed = 1
            current_load = 0
            for w in weights:
                if current_load + w > max_load:
                    days_needed += 1
                    current_load = 0
                current_load += w
            return  days_needed
        
        l = max(weights)
        r = sum(weights)
        res = r

        while l <= r:
            mid = (l + r) // 2
            days_needed = daysNeeded(mid)
            if days_needed <= days:
                res = mid
                r = mid - 1
            else:
                l = mid + 1

        return res
            

         
        