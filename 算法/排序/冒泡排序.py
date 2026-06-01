'''
基本思想：每次只关注两个相邻的数字，通过多次比较和交换将最大元素逐步‘冒泡’到数组末尾
'''

n = int(input())
nums = list(map(int,input().split()))

for i in range(1, n):
    for j in range(0, n - 1):
        if nums[j] > nums[j + 1]:
            # 交换位置将最大值放到末尾
            nums[j] , nums[j + 1] = nums[j + 1], nums[j]

print(' '.join(map(str,nums)))