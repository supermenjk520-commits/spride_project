import itertools
'''

'''
MOD = 1000000007
def get_preums(a):
    sum = list(itertools.accumulate(a))
    sum = [x % MOD for x in sum]
    return sum

def get_sum(sum,l,r):
    if l == 0:
        return sum[r]
    else:
        return (sum[r] - sum[l - 1] + MOD) % MOD

n,m = map(int,input().split())
a = list(map(int,input().split()))

# 存a数组1到5次方的前缀和
sum_list = []
for i in range(1,6):
    tmp_a = [x ** i for x in a]
    sum_list.append(get_preums(tmp_a))
# print(sum_list)
for _ in range(m):
    l,r,k = map(int,input().split())
    res = get_sum(sum_list[k - 1],l - 1,r - 1)
    print(res)


