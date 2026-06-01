
'''
dp[i][j] 表示前i件物品，体积为j的总价值
dp[0][0] = 0
        拿物品    : dp[i][j] = dp[i - 1][j - v[i]] + value[i]
        不拿物品  : dp[i][j] = dp[i - 1][j]
        dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - v[i]] + value[i])
'''

def ans_1():
    n,bag_v = map(int,input().split())

    dp = [[0] * (bag_v + 1) for _ in range(n + 1)]

    # 遍历物品
    for i in range(1,n + 1):
        wi,vi = map(int,input().split())
        for j in range(0,bag_v + 1):
            # 不放物品
            if j < wi:
                dp[i][j] = dp[i - 1][j]
                # 放物品
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - wi] + vi)

    print(dp[n][bag_v])


def ans_2():
    # dp[i] 表示体积为i物品的总价值
    N, V = map(int,input().split())
    dp = [0] * (V + 1)
    for i in range(1,N + 1):
        wi, vi = map(int, input().split())
        # 从大到小遍历
        for j in range(V,wi - 1,-1):
            dp[j] = max(dp[j],dp[j - wi] + vi)

    print(dp[-1])
ans_2()