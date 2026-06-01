

def simulate_robot(comment):
    # 初始化坐标
    x , y = 0, 0
    # 定义方向  0 : 北  1 : 东  2 : 南  3 : 西
    dir = [(0, 1), (-1, 0), (0, -1), (0, 1)]

    # 初始化方向
    n = 0
    for i in comment:
        if i == 'G':
            dx , dy = dir[n]
            x , y = x + dx, y + dy
        if i == 'L':
            # 转换方向l,m
            n = (n - 1) % 4
        if i == 'R':
            n = (n + 1) % 4
    return (x,y)

if __name__ == '__main__':
    print(simulate_robot('GGLLG'))