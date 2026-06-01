
'''
查找区间
'''
n,s = map(int,input().split())
a = list(map(int,input().split()))

# 双指针
l = 0
ans = float('inf')
# 区间和
sum_val = 0

for r in range(n):
    sum_val += a[r]

    while sum_val >= s:
        # 更新答案
        ans = min(ans,r - l + 1)
        # 缩小窗口
        sum_val -= a[l]
        l += 1

print(ans if ans != float('inf') else 0)


