class Solution:
    def numTrees(self, n: int) -> int:
        '''
        1.dp[i] 第i个节点含有的最多二叉树
        2.dp[0] = 1     dp[1] = 1   dp[2] = 2
        3.递推公式
        i = 3       dp[3] = dp[0]*dp[2] + dp[1]*dp[1] + dp[2]*dp[0]
        头结点为 1  左节点为 dp[0] 右节点为dp[2]    2
        头结点为 2  左节点为 dp[1] 右节点为dp[1]    1
        头结点为 3  左节点为 dp[2] 右节点为dp[0]    2
        dp[i] += dp[j - 1]*dp[i - j]
        '''
        dp = [0]*(n + 1)
        dp[0] = 1
        for i in range(1,n + 1):
            for j in range(1,i + 1):
                dp[i] += dp[j - 1]*dp[i - j]
        return dp[n]

if __name__ == '__main__':
    s = Solution()
    print(s.numTrees(3))
    print(s.numTrees(1))