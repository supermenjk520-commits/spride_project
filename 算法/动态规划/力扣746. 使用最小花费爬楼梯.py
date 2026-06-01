from typing import List


class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # 1.初始化dp[i]含义 爬上第i的楼梯所需要的金币
        # 2.确定递推公式
        # 有两种途径可以得到dp[i]
        # dp[i] = dp[i - 1] + cost[i - 1]
        # dp[i] = dp[i - 2] + cost[i - 2]
        # 选择最小的那个
        # 3.初始化dp[] 你可以选择从下标为 0 或下标为 1 的台阶开始爬楼梯
        #         1     1   1     1 1     1
        # cost = [1,100,1,1,1,100,1,1,100,1]
        # dp =   [0 ,0 ,1,2,2,3  ,3,4,4  ,5,6]
        # 所以dp[0] = 0 ,dp[1] = 0
        dp = [0]*(len(cost)+1)
        dp[0] = 0
        dp[1] = 0
        # 4.确定遍历顺序  从前往后遍历cost
        for i in range(2,len(cost) + 1):
            dp[i] = min(dp[i - 1] + cost[i - 1],dp[i - 2] + cost[i - 2])


        return dp[len(cost)]

if __name__ == '__main__':
    s = Solution()
    print(s.minCostClimbingStairs([5,15,20]))
    print(s.minCostClimbingStairs([1,100,1,1,1,100,1,1,100,1]))