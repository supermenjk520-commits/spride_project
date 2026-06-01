
'''
求解 a**b % c
'''
a,b,c = map(int,input().split())

def ksm(a,b,c):
    if b == 0:
        return 1
    if b == 1:
        return a % c

    ans = ksm(a,b//2,c)
    ans = ans * ans % c
    if b % 2 == 1:
        ans = a * ans % c
    return ans
print(ksm(a,b,c))
