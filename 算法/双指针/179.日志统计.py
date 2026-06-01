from collections import defaultdict

n,d,k = map(int,input().split())

arr = defaultdict(list)
# 将每个id的元素添加到一起
for _ in range(n):
    ts,id = map(int,input().split())
    arr[id].append(ts)

# 计算每个id是否在区间内

ans_id = list()
# 遍历每一个帖子
for id,ts in arr.items():
    ts.sort()
    l = 0
    for r in range(len(ts)):
        # 判断是否在时间范围内
        while ts[r] - ts[l] >= d:
            l += 1
        # 检查数量
        if r - l + 1 >= k:
            ans_id.append(id)
            break

ans_id.sort()
for id in ans_id:
    print(id)