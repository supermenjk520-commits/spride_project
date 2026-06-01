import itertools

# 求出a的前缀和
def get_presum(a):
    sum = list(itertools.accumulate(a))
    return sum

# 求区间a[l] + ... + a[r]之间的和
def get_sum(sum,l,r):
    if l == 0:
        return sum[r]
    else:
        return sum[r] - sum[l-1]

a = [1,2,3,4,5]
sum = get_presum(a)

print(get_sum(sum,1,len(a)-1))