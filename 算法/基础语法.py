# 示例 1.生成1到10的平方
squares = [i**2 for i in range(1,11)]
# 输出[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# 示例 2.过滤出1到20中的偶数
ou_num = [i for i in range(1,21) if i % 2 == 0]
# 输出[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

# 示例 3. 键输入的字符串列表转换为整数列表
# input_data = list(map(int,input().split()))  # 输入 1 2 3 4 5 6
# 使用列表推导式实现
input_data = [int(i) for i in input().split()]
# 输出[1,2,3,4,5,6]


# 示例 4.生成一个 n x n 的零矩阵
zero_list = [[0 for _ in range(3)] for _ in range(3)]
# 输出[[0, 0, 0], [0, 0, 0], [0, 0, 0]]

# 示例 5.快速生成一个长度为n的斐波那契数列
n = 10
fib = [0,1]
[fib.append(fib[-1] + fib[-2]) for _ in range(n - 2)]
# 输出[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

# 示例 6.将二维列表展平为一维列表
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flatten = [x for row in matrix for x in row]
# 输出[1, 2, 3, 4, 5, 6, 7, 8, 9]

# 示例 7.快速统计字符串中每个字符出现的次数
s = 'python hello word！'
char_count = {char : s.count(char) for char in set(s)}
# 输出{'d': 1, 'h': 2, 't': 1, ' ': 2, 'e': 1, 'y': 1, 'n': 1, 'w': 1, 'l': 2, 'p': 1, '！': 1, 'o': 3, 'r': 1}

# 示例 8.生成循环索引
n = 5
for i in range(n * 2):
    idx = i % 5
    print(idx,end=' ')
# 输出0 1 2 3 4 0 1 2 3 4

# 示例 9.生成二维网络坐标
rows,cols = 2, 3
grid = [(i,j) for i in range(rows) for j in range(cols)]
# 输出[(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
