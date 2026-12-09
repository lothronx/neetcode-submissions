class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRS = [[1,0],[-1,0],[0,1],[0,-1]]
        R = len(grid)
        C = len(grid[0])

        res = 0

        def dfs(r,c):
            if grid[r][c] == "0":
                return
            grid[r][c] = "0"
            for rr, cc in DIRS:
                nr = rr + r
                nc = cc + c
                if 0 <= nr < R and 0 <= nc < C:
                    dfs(nr,nc)


        for r in range(R):
            for c in range(C):
                if grid[r][c] == "1":
                    dfs(r,c)
                    res += 1
        
        return res
        