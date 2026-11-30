class Solution:
    def leastBricks(self, wall: list[list[int]]) -> int:
        counts = Counter()
        for row in wall:
            edge = 0
            for brick in row[:-1]:      # 跳过最后一块，不统计墙的右边界
                edge += brick
                counts[edge] += 1
        return len(wall) - max(counts.values(), default=0)


                

        