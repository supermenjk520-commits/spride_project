'''
dp[i] 以i结尾的最长上升子序列的长度

dp[i] = max(dp[j] + 1)  dp[i] > dp[i - 1]
a    1 4 3 2 5 6
dp   1 2 2 2 3 4

'''

n = int(input())
a = [0] + list(map(int,input().split()))

dp = [0] * (n + 1)
dp[0] = 0

for i in range(1,n + 1):
    # 更新dp[i]  至少包含自己
    dp[i] = 1
    for j in range(1,i):
        if a[i] > a[j]:
            dp[i] = max(dp[j] + 1,dp[i])

print(max(dp))