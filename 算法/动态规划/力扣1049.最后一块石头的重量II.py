from typing import List


class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        '''
        1.dp[i] 表示背包空间为 i 背包的总价值
        2.dp[j] = max(dp[j],dp[j - stones[i] + stones[i])
        3.dp[0] = 0

        '''

        target = sum(stones) // 2
        dp = [0] * (target + 1)
        for stone in stones:
            for j in range(target,stone - 1,-1):
                dp[j] = max(dp[j], dp[j - stone] + stone)

        return sum(stones) - dp[target]*2

if __name__ == '__main__':
    s = Solution()
    print(s.lastStoneWeightII([2,7,4,1,8,1]))
    print(s.lastStoneWeightII([31,26,33,21,40]))