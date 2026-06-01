

# print(len(list(sum(map(int,str(num))) for num in range(1,202505) if num % 5 == 0)))


n = 9**10000 - 8**10000*2 + 7**10000
# print(n % 1000000007)

# 适合多组数据
while True:
    try:

        n, m = map(int, input().split())

        a = list(map(int, input().split()))

        # 定义一个差分数组
        diff = [0] * (n + 1)
        diff[0] = a[0]
        # 初始化差分数组
        for i in range(1, n):
            diff[i] = a[i] - a[i - 1]
        # 进行m次操作，每次对区间[x,y]加上z
        for _ in range(m):
            x, y, z = map(int, input().split())
            x -= 1
            y -= 1
            diff[x] += z
            diff[y + 1] -= z
        # 还原差分数组
        a[0] = diff[0]
        for i in range(1, n):
            a[i] = diff[i] + a[i - 1]
        print(' '.join(map(str, a)))
    except:
        break