'''
dp[n] 表示n个空位有多少种组合
dp[n] = dp[n-1] + dp[n-k-1]

'''

n,k = map(int,input().split())

dp = [0]*(n + 1)
dp[0] = 1
MOD = 1000000007

for i in range(1,n + 1):
    # 放置
    if i - k - 1 >= 0:
        # dp[i - 1]放置  dp[i - k - 1]不放置
        dp[i] = (dp[i - 1] + dp[i - k - 1]) % MOD
    else:
        dp[i] = (dp[i - 1] + 1) % MOD

print(dp[n])

