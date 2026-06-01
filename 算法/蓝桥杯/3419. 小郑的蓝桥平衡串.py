import itertools

def get_presum(a):
    sum = list(itertools.accumulate(a))
    return sum

# 求区间a[l] + ... + a[r]之间的和
def get_sum(sum,l,r):
    if l == 0:
        return sum[r]
    else:
        return sum[r] - sum[l-1]

s = input()
n = len(s)
a = []
for i in s:
    if i == 'L':
        a.append(1)
    else:
        a.append(-1)
# 查看前缀和是否为0
sum = get_presum(a)
ans = 0
for l in range(n):
    for r in range(l,n):
        if get_sum(sum,l,r) == 0:
            ans = max(ans, r - l + 1)
print(ans)