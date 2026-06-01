import heapq


# 每次取出最小的两个相加

n = int(input())
arr = list(map(int,input().split()))
# 列表转换为堆

heapq.heapify(arr)
ans = 0
while len(arr) >= 2:
    x = heapq.heappop(arr)
    y = heapq.heappop(arr)
    heapq.heappush(arr,x + y)
    ans += x + y

print(ans)