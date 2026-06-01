

n,m,k = map(int,input().split())
a = list(map(int,input().split()))

ans = 0
tot = [0]*n
for l in range(n):
    if a[l] >= m:
        tot[l] = 1
# print(tot)


for i in range(n):
    sum_val = 0
    for j in range(i,n):
        sum_val += tot[j]
        if sum_val >= k:
            ans += 1
print(ans)