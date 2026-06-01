
n = int(input())
ans_list = []

if n == 1:
    ans_list.append(0)
if n >= 2:
    ans_list.append(2)
l = 3

while l < n:
    # 先假设是质数
    is_prime = True
    for i in range(2, int(l ** 0.5) + 1):
        if l % i == 0:
            is_prime = False
            break
    if is_prime:
        ans_list.append(l)
    l += 1

print(*ans_list)
print(len(ans_list))