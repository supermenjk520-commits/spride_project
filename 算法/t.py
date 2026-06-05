


def bin_2(n):
    res = ''
    while n > 0:
        res = str(n % 2) +res
        n = n // 2
    return res
print(bin_2(10))