'''
基本思想：通过不断选择剩余元素中的最小值，并将器放到已排序部分的末尾

'''
# 输入元素个数
n = int(input())
# 获取元素列表
nums = list(map(int,input().split()))

# 循环遍历数组  定义双指针移动比较最小值 所以范围[0 , n - 1)
for i in range(n - 1):
    # 查找最小值
    min_value = nums[i]
    min_idx = i
    for j in range(i,n):
        if nums[j] < min_value:
            min_value = nums[j]
            min_idx = j
    nums[min_idx],nums[i] = nums[i],nums[min_idx]

print(' '.join(map(str,nums)))

