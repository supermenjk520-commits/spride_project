
# dp[i] 表示第i层楼梯有多少种方法
n,m = map(int,input().split())

a = list(map(int,input().split()))

dp = [0] * (n + 1)
val = [0] * (n + 1)
dp[0] = 1
# 排除第一个楼梯是坏的情况
dp[1] = 1 - val[1]

# 记录坏楼梯为1
for i in a:
    val[i] = 1

for j in range(2,n + 1):
    if val[j] == 1:
        continue
    dp[j] = (dp[j - 1] + dp[j - 2]) % 1000000007

print(dp[n])
