

n = int(input())

arr = [0] + list(map(int,input().split()))
G = [[] for _ in range(n + 1)]
for i in range(n - 1):
    u,v = map(int,input().split())
    # 邻接表存储
    G[u].append(v)
    G[v].append(u)

dp = [[0,0] for i in range(n + 1)]
# dp[u][0]  表示以u为更根节点的树下，不选择u的最大值
# dp[u][1]  表示以u为更根节点的树下，选择u的最大值

def dfs(u,fa):
    # 遍历所有u的儿子
    dp[u][1] = arr[u]
    dp[u][0] = 0
    for v in G[u]:
        if v == fa:continue
        dfs(v,u)
        # 选择U则所有子树v不可以选择器对应的根节点
        dp[u][1] += dp[v][0]
        # 不选择u,每个子树v可以自由决定选不选，那个更大
        dp[u][0] += max(dp[v][0],dp[v][1])
dfs(1,0)
print(max(dp[1][0],dp[1][1]))