'''
输入一个整数输出他的反转数
'''
import sys

# 查看递归深度
# current_limt = sys.getrecursionlimit()
# print(current_limt)

# # 修改递归深度
# sys.setrecursionlimit(20000)
# print(sys.getrecursionlimit())

def get_muns(nums,res=0):
    if nums == 0:
        return res
    return get_muns(nums//10,res*10 + nums % 10)


if __name__ == '__main__':
    nums = int(input())
    print(get_muns(nums))