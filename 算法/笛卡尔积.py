import itertools
import operator

# # 两个序列的笛卡尔积
# p1 = itertools.product('AB','12')
# print(list(p1))
#
# p2 = itertools.product('AB','12','+-')
# print(list(p2))
#
# # repeat = 2  等价于 ('AB' ，'AB')
# p3 = itertools.product('AB',repeat = 2)
# print(list(p3))

# 指定个元素排列  (A,B)  (B,A)  被认为不等
# perms = itertools.permutations('ABCD',2)
# print(list(perms))

# 指定个元素排列  (A,B)  (B,A)  被认为相等
# perms2 = itertools.combinations('ABCD',2)
# print(list(perms2))
#
# # 允许重复出现(A,A)
# perms3 = itertools.combinations_with_replacement('ABC',2)
# print(list(perms3))

data = [1,2,3,4,5]
# 累计求和(前缀和)
acc_sum = itertools.accumulate(data)
print(list(acc_sum))
# 累计求积(前缀积)
acc_prod = itertools.accumulate(data,func=operator.mul)
print(list(acc_prod))
# 累计最大值
acc_max = itertools.accumulate(data,func=max)
print(list(acc_max))

