'''
基本思想：把数组分成“已排序部分”和“未排序部分”，每次从未排序部分取一个元素，插入到已排序部分的合适位置。
'''

n = int(input())
# nums = list(int(input()) for _ in range(n))
nums = list(map(int,input().split()))

for i in range(n):
    value = nums[i]
    insert_idx = 0
    for j in range(i - 1, -1 ,-1):
        if nums[j] > value:
            nums[j + 1] = nums[j]
        else:
            insert_idx = j + 1
            break
    nums[insert_idx] = value
print(' '.join(map(str,nums)))


