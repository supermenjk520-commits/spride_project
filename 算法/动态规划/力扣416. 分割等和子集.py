from typing import List


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        '''
        1.dp[i] 背包空间为 i时的总价值
        2.dp[i] = i 背包装满
        dp[j] = max(dp[j],dp[j - weight[i]] + value[i])

        3. dp[0] = 0

        '''
        target = sum(nums) // 2
        if sum(nums) % 2 != 0:
            return False
        dp = [0] * (target + 1)
        # 先遍历物品
        for num in nums:
            for j in range(target,num - 1,-1):
                dp[j] = max(dp[j], dp[j - num] + num)
        return dp[-1] == target


if __name__ == '__main__':
    s = Solution()
    print(s.canPartition([1,5,11,5]))
    print(s.canPartition([1,2,3,5]))