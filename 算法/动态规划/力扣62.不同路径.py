class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # 1.dp[i][j] 表示走到（i,j）需要的  步数
        # 2.确定递推公式
        # dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
        # 3.确定初始化
        # 因为方向固定从左或从下运动
        # for i in range(m) dp[i][0] = 1
        # for j in range(n) dp[0][j] = 1
        # 4.确定遍历顺序从上到下从左到右
        dp = [[0]*n for _ in range(m)]
        for i in range(m):
            dp[i][0] = 1
        for j in range(n):
            dp[0][j] = 1

        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

        return dp[m - 1][n - 1]
if __name__ == '__main__':
    s = Solution()
    print(s.uniquePaths(3,3))
    print(s.uniquePaths(3,7))
    print(s.uniquePaths(3,2))