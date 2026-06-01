

w = int(input())

n = int(input())
# 接收纪念品的价格
arr = [int(input()) for _ in range(n)]
# print(arr)

# 排序
arr.sort()
print(arr)
# 思路：最小的和最大的配对 如果 小于w 则为一组

l, r = 0 ,n - 1
ans = 0

while r >= l:
    if arr[l] + arr[r] <= w:
        ans += 1
        l += 1
        r -= 1
    else:
        r -= 1
        ans +=1
print(ans)

