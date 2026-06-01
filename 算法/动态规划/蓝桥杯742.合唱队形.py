'''
队形 = 最长上升子序列 + 最长下降子序列
dp1[i] : 以i结尾的最长上升子序列
dp2[i] ； 以i开头的最长下降子序列
'''


n = int(input())
a = [0] + list(map(int,input().split()))

# 以i结尾的最长上升子序列
dp1 = [0] + [1] * (n + 1)

for i in range(1,n + 1):
    # 更新dp[i]
    for j in range(1,i + 1):
        if a[i] > a[j]:
            dp1[i] = max(dp1[j] + 1,dp1[i])

dp2 = [0] + [1]*(n + 1)
# 以i开头的最长上升子序列
for i in range(n,0,-1):
    # 更新dp[i]
    for j in range(i + 1,n + 1):
        if a[i] > a[j]:
            dp2[i] = max(dp2[i],dp2[j] + 1)

ans = max([dp1[i] + dp2[i] - 1 for i in range(1,n + 1)])

print(n - ans)