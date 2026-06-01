

n = int(input())

arr = [list(map(int,input().split())) for _ in range(n)]

m = [arr[i][0] for i in range(len(arr))]
l = [arr[i][1] for i in range(len(arr))]

m.sort()
l.sort()

x,y = 0 , 0
ans = 0
while y < n:
    if m[x] < l[y]:
        ans += 1
        x += 1
        y += 1
    else:
        y += 1

print(ans)