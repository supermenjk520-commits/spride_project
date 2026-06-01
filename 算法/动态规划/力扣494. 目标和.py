from typing import List


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        '''
        加法和  x   减法和  sum - x
        target = x - (sum - x)   x = (target + sum)/2
        1.dp[i]相当于  空间为 i 的背包装满有多少种方法
        2.  已知 背包    方法
                  1      dp[4]种 方法凑成dp[5]
                  2      dp[3]种 方法凑成dp[5]
                  3      dp[2]种 方法凑成dp[5]
                  5      dp[1]种 方法凑成dp[5]
                  dp[5] = dp[1] + dp[2] + dp[3] + dp[4]
        dp[j] += dp[j - num[i]]
        3.
        '''
        total_num = sum(nums)
        # 判断特殊条件
        if abs(target) > total_num:
            return 0
        if (total_num + target) % 2 == 1:
            return 0

        dp = [0] * (total_num + 1)
        # 目标和
        target_sum = (total_num + target) // 2
        dp[0] = 1
        # 遍历背包
        '''
        (1) 为什么倒序？
        这是 01 背包的核心要求：每个数字只能用一次
        如果正序遍历（j from num to target_sum），同一个数字会被重复使用多次（变成完全背包）
        倒序遍历能保证每个数字 num 只被计算一次，符合 "每个数只能加或减一次" 的题意
        (2) 为什么终止于 num - 1？
        内层循环的核心逻辑是 dp[j] += dp[j - num]
        当 j < num 时，j - num 会变成负数，而我们的 dp 数组下标从 0 开始，没有负数下标
        所以循环到 num 就可以停止，写成 num - 1 是因为 range 的终止值是开区间（不包含）
        '''
        for num in nums:
            for j in range(target_sum,num - 1,-1):
                dp[j] += dp[j - num]

        return dp[target_sum]
if __name__ == '__main__':
    s = Solution()
    print(s.findTargetSumWays([1,1,1,1,1],3))
    print(s.findTargetSumWays([1],1))