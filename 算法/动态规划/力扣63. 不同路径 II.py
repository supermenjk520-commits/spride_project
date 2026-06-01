from typing import List


class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        '''
        1.dp[i][j] 含义为起点到（i,j）位置的路径数
        2.dp[i][j] = dp[i-1][j] + dp[i][j-1]
        3.初始化dp 因为有障碍物所以要进行判断 obs[i][j] == 0  遇到障碍结束
        4.遍历方向从上到下
        [0, 0, 0]
        [0, 1, 0]
        [0, 0, 0]
        [0, 0, 0]

        '''
        n = len(obstacleGrid)
        m = len(obstacleGrid[0])
        dp = [[0]*m for _ in range(n)]
        if obstacleGrid[0][0] == 1 or obstacleGrid[n - 1][m - 1] == 1:return 0

        for i in range(n):
            if obstacleGrid[i][0] == 0:
                dp[i][0] = 1
            else:
                break
        for j in range(m):
            if obstacleGrid[0][j] == 0:
                dp[0][j] = 1
            else:
                break
                # 从第二行开始
        for i in range(1,n):
            for j in range(1,m):
                if obstacleGrid[i][j] == 1:
                    continue
                dp[i][j] = dp[i-1][j] + dp[i][j-1]
        return dp[n - 1][m - 1]

if __name__ == '__main__':
    s = Solution()
    print(s.uniquePathsWithObstacles(obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]))
    print(s.uniquePathsWithObstacles(obstacleGrid = [[0,1],[0,0]]))