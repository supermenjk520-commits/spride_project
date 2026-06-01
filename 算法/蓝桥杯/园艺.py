#
# n = int(input())
# arr = list(map(int,input().split()))
# ans = 1
# # 枚举步长
# for d in range(1,n):
#     # 设置起点
#     for i in range(d):
#         count = 1
#         prve = arr[i]
#         # 按步长跳
#         for j in range(i + d,n,d):
#             if arr[j] > prve:
#                 count += 1
#             else:
#                 count = 1
#             prve = arr[j]
#
#             ans = max(ans,count)
#
# print(ans)



n = int(input())
# 从一开始
h = [0] + list(map(int,input().split()))
ans = 1
for d in range(1,n):
    # 以第 i 棵树结尾、间隔为 d 的最长递增序列长度
    dp = [1]*(n + 1)
    # i
    # i   i - d
    # i   i - d   i - 2d
    for i in range(d + 1,n + 1):
        if h[i] > h[i - d]:
            dp[i] = dp[i - d] + 1
        ans = max(ans,dp[i])

print(ans)











