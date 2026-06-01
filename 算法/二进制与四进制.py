


def bin_search_2(n):
    res = ''
    while n > 0:
        res = str(n % 2) + res
        n = n // 2
    return res

def bin_search_4(n):
    res = ''
    while n > 0:
        res = str(n % 4) + res
        n = n // 4
    return res
num = bin_search_2(10)

ans = []
for i in range(1,2025):
    sum_2 = sum([int(j) for j in bin_search_2(i)])
    sum_4 = sum([int(j) for j in bin_search_4(i)])
    if sum_2 == sum_4:
        ans.append(i)
    else:
        continue
print(len(ans))