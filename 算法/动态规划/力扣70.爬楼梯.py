class Solution:
    def climbStairs(self, n: int) -> int:
        # 初始化dp[i]含义 表示第i层楼梯有dp[i] 中方法
        # 1111   211 121 112 22  第4层
        # 11111 2111 1211 1121 1112 221 212 122
        # dp[n] = dp[n-1] + pd[n-2]
        dp = [0,1,2]
        if n > 2:
            for i in range(3,n + 1):
                dp.append(dp[i - 1] + dp[i - 2])
        return dp[n]

if __name__ == '__main__':
    s = Solution()
    print(s.climbStairs(2))
    print(s.climbStairs(4))
    print(s.climbStairs(5))
    print(s.climbStairs(6))