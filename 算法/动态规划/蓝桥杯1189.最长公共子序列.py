'''
dp[i][j] 表示a数组前i个，b数组前j个最长子序列长度
'''

n,m = map(int,input().split())

a = [0] + list(map(int,input().split()))
b = [0] + list(map(int,input().split()))

dp = [[0] * (m + 1) for i in range(n + 1)]

for i in range(1,n + 1):
    for j in range(1,m + 1):
        if a[i] == b[j]:
            dp[i][j] = dp[i - 1][j - 1] + 1
        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

print(dp[n][m])

# 求公共子序列
x,y = n,m
ans = []
while x != 0 and y != 0:
    if dp[x][y] == dp[x - 1][y]:
        x -= 1
    elif dp[x][y] == dp[x][y - 1]:
        y -= 1
    else:
        # dp[i] == dp[j]
        ans.append(a[x])
        x -= 1
        y -= 1
print(ans[::-1])
