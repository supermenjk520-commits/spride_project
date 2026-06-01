

s = input()
# 双指针
l, r = 0 , len(s) - 1
ok = 'Y'
while l <= r:
    if s[r] == s[l]:
        r -= 1
        l += 1
    else:
        ok = 'N'
        break
print(ok)