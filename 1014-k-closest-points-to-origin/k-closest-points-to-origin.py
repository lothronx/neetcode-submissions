class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []
        res = []
        for p in points:
            heappush(heap, (-(p[0] ** 2 + p[1] ** 2), p))
            if len(heap) > k:
                heappop(heap)
        
        for _ in range(k):
            res.append(heappop(heap)[1])
        
        return res


        