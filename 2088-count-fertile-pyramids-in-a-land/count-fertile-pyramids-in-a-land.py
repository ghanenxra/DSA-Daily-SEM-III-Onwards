class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        total = 0

        reg_dp = [[0] * n for _ in range(m)]
        r = m - 1
        while r >= 0:
            c = 0
            while c < n:
                if grid[r][c] == 1:
                    if r + 1 < m and c - 1 >= 0 and c + 1 < n:
                        down = reg_dp[r + 1][c]
                        if reg_dp[r + 1][c - 1] < down:
                            down = reg_dp[r + 1][c - 1]
                        if reg_dp[r + 1][c + 1] < down:
                            down = reg_dp[r + 1][c + 1]
                        reg_dp[r][c] = 1 + down
                    else:
                        reg_dp[r][c] = 1
                    if reg_dp[r][c] > 1:
                        total += reg_dp[r][c] - 1
                c += 1
            r -= 1

        inv_dp = [[0] * n for _ in range(m)]
        r = 0
        while r < m:
            c = 0
            while c < n:
                if grid[r][c] == 1:
                    if r - 1 >= 0 and c - 1 >= 0 and c + 1 < n:
                        up = inv_dp[r - 1][c]
                        if inv_dp[r - 1][c - 1] < up:
                            up = inv_dp[r - 1][c - 1]
                        if inv_dp[r - 1][c + 1] < up:
                            up = inv_dp[r - 1][c + 1]
                        inv_dp[r][c] = 1 + up
                    else:
                        inv_dp[r][c] = 1
                    if inv_dp[r][c] > 1:
                        total += inv_dp[r][c] - 1
                c += 1
            r += 1

        return total
        # for i in range(m-1):
        #     for j in range(n-1):
        #         if grid[i][j]==1:
        #             dp[r][c]=1+min(dp[r+1][c-1], dp[r+1][c],dp[r+1][c+1])

        # return dp