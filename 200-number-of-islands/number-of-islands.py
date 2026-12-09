class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]
        R = len(grid)
        C = len(grid[0])
        seen = set()
        res = 0

        def dfs(r, c):
            if not (0 <= r < R and 0 <= c < C):
                return
            if grid[r][c] == "0":
                return
            if (r,c) in seen:
                return
            seen.add((r,c))
            for rr, cc in DIRS:
                dfs(r + rr, c + cc)
        
        for r in range(R):
            for c in range(C):
                if grid[r][c] == '1' and (r,c) not in seen:
                    dfs(r,c)
                    res += 1
        
        return res
        