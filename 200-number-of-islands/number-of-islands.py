class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]
        R = len(grid)
        C = len(grid[0])
        res = 0

        def bfs(r, c):
            q = deque([(r, c)])
            grid[r][c] = "0"
            while q:
                r, c = q.popleft()
                for rr, cc in DIRS:
                    if 0 <= r + rr < R and 0 <= c + cc < C and grid[r + rr][c + cc] == "1":
                        grid[r + rr][c + cc] = "0"
                        q.append((r + rr, c + cc))
        
        for r in range(R):
            for c in range(C):
                if grid[r][c] == '1':
                    bfs(r,c)
                    res += 1
        
        return res
        
        