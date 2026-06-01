'''
查找 ABBA 四位数
能被13整除
'''

def find_special_numbers():
    # 构造四位数
    for A in range(1,10):
        for B in range(10):
            nums = A*1000 + B*100 + B*10 + A
            if nums % 13 == 0:
                print(nums)
if __name__ == '__main__':
    find_special_numbers()