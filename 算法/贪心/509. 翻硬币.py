

'''
思路：
对比原始字符串和目标字符串，如果不对等就翻
'''

start = list(input())
end = list(input())


ans = 0
for idx in range(len(start)):
    if start[idx] == end[idx]:
        continue
    if start[idx + 1] == '*':
        start[idx + 1] = 'o'
    else:
        start[idx + 1] = '*'
    ans += 1
print(ans)