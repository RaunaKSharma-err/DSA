def countPyramids(grid):
    m, n = len(grid), len(grid[0])
    def count(grid):
        dp = [row[:] for row in grid]
        ans = 0
        for r in range(m - 2, -1, -1):
            for c in range(1, n - 1):
                if grid[r][c] == 1:
                    dp[r][c] = 1 + min(dp[r + 1][c - 1],dp[r + 1][c],dp[r + 1][c + 1])
                    ans += dp[r][c] - 1
        return ans
    normal = count(grid)
    inverted = count(grid[::-1])
    return normal + inverted

print(countPyramids([[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]))