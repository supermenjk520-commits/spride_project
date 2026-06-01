'''
公鸡10钱，母鸡5钱，小鸡3只1钱，有100钱，要买100只鸡
'''

# 枚举
'''
公鸡范围 [0 ~ 100 // 5 + 1]
母鸡范围 [0 ~ 100 // 3 + 1]
小鸡范围 [100 * 3]
'''
# for i in range(100 // 5 + 1):
#     hans = (100 - 5*i) + 1
#     for j in range(hans):
#         chiren = 100 - i - j
#         if i*5 + j*3 + chiren/3 == 100:
#             print(f'公鸡：{i},母鸡：{j}，小鸡：{chiren}')

for i in range(100//5 + 1):
    # 可以通过公鸡数推算出母鸡数
    #   h = (100 - 7r) / 4
    if (100 - 7*i) % 4 != 0:
        continue
    hans = (100 - 7*i) // 4
    chicks = 100 - hans - i
    if i*5 + hans*3 + chicks/3 == 100 and i >=0 and hans >= 0 and chicks %3 == 0:
        print(f'公鸡：{i},母鸡：{hans}，小鸡：{chicks}')



