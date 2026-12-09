class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        DIRS = [[0,1], [0, -1], [1,0], [-1,0]]
        R = len(grid)
        C = len(grid[0])

        fresh = 0
        res = 0
        rotten = deque()

        for r in range(R):
            for c in range(C):
                if grid[r][c] == 2:
                    rotten.append((r,c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        while rotten and fresh > 0:
            for _ in range(len(rotten)):
                r,c = rotten.popleft()
                for rr, cc in DIRS:
                    nr = rr + r
                    nc = cc + c
                    if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        rotten.append((nr, nc))
                        fresh -= 1
            res += 1
        
        
        return res if not fresh else -1
