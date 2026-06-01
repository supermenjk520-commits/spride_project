# 寻找到第2025个质数


# 判断是否为质数
def is_primes(num):
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    # 如果一个数 n 不是质数，那么它一定可以分解成两个因数 a×b（a≤b），且 a 一定 ≤√n，b 一定 ≥√n
    # 只遍历奇数，因为偶数除了2都不是质数
    for i in range(3,int(num ** 0.5) + 1,2):
        if num % i == 0:
            return False
    return True

target = 2025
n = 2
while target > 0:
    if is_primes(n):
        target -= 1
        result = n
    n += 1
print(result)



