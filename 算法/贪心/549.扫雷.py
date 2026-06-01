
n,m = map(int,input().split())


# 初始化一个二维数组

arr = [list(map(int,input().split())) for _ in range(n)]
#         右    左     上    下    右上    左上    右下   左下
dics = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
# print(arr)

ans = [[0]*m for _ in range(n)]
# 判断周围有无地雷
for i in range(n):
    for j in range(m):
        if arr[i][j] == 1:
            ans[i][j] = 9
        else:
            ans[i][j] = 0
            # 遍历方向数组拿到变化量 统计当前位置 (i,j) 周围 8 个格子的地雷数量
            for k in range(8):
                x = i + dics[k][0]
                y = j + dics[k][1]
                if 0 <= x < n and 0 <= y < m:  #  边界判定
                    ans[i][j] += arr[x][y]
# 解包输出二维数组
for i in ans:
    print(*i)
