class Solution:
    def integerBreak(self, n: int) -> int:
        '''
        1.dp[i]  整数i可以拆分的最大乘积
        2.max(j * (n - j),j * dp[i -1],dp[i])
        3.dp[0] = 0 dp[1] = 0 dp[2] = 1

        '''
        dp = [0]*(n+1)
        dp[0] = dp[1] = 0
        dp[2] = 1

        for i in range(3,n + 1):
            for j in range(1, int(i/2) + 1):
                # 固定一个dp[i] 是为了取最大值
                dp[i] = max(j * (i - j),j * dp[i - j],dp[i])
        return dp[n]

if __name__ == '__main__':
    s = Solution()
    print(s.integerBreak(2))
    print(s.integerBreak(10))