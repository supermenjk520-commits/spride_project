'''
1.dp[i][j]  表示从下标为[0-i]的物品里任意取，放进容量为j的背包的最大价值            体积    价值
    背包体积  0   1   2   3   4   5                                 物品 0    1     15
物品 0       0   15  15  15  15  15                                物品 1    3     20
物品 1       0   15  15  15  20  20                                物品 2    4     30
物品 2       0
2.      不放物品 i  : dp[i - 1][j]
        放物品 i   : dp[i - 1][j - v[i]] + value[i]
        max(dp[i - 1][j], dp[i - 1][j - weight[i]] + value[i])

3.初始化

'''
# 解法一 二维dp数组
# 物品个数  背包空间
def ans1():
    n , bagweight = map(int,input().split())
    weight = list(map(int,input().split()))
    value = list(map(int,input().split()))
    dp = [[0]*(bagweight + 1) for _ in range(n)]
    # 初始化背包物品的价值，当能存放物品0时，将物品的价值作为初始值
    for j in range(weight[0], bagweight + 1):
        dp[0][j] = value[0]

    for i in range(1,n):
        for j in range(bagweight + 1):
            # 不放物品
            if j < weight[i]:
                dp[i][j] = dp[i - 1][j]
            # 放物品
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - weight[i]] + value[i])

    print(dp[n - 1][bagweight])


# 解法二 :一维dp数组
def ans2():
    '''
    1.dp[i]  背包空间为i是物品的总价值
    2.  不放物品 : dp[0] = 0
        放物品 : dp[i] = dp[i - weight[i]] + value[i]
        dp[i] = max(dp[i], dp[i - weight[i]] + value[i])
    3.初始化dp
    dp[0] = 0
    '''
    n , bagweight = map(int,input().split())
    weight = list(map(int,input().split()))
    value = list(map(int,input().split()))

    dp = [0]*(bagweight + 1)
    dp[0] = 0
    # 先遍历物品 在遍历背包
    for i in range(n):  # 应该先遍历物品，如果遍历背包容量放在上一层，那么每个dp[j]就只会放入一个物品
        for j in range(bagweight,weight[i]-1, -1):  #倒序遍历背包容量是为了保证物品i只被放入一次
                dp[j] = max(dp[j], dp[j - weight[i]] + value[i])
    print(dp[bagweight])

ans2()
