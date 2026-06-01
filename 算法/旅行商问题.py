'''
一位旅行商从A地址出发 访问 B , C , D 三个城市各一次，最后回到 A 求最短距离
'''

import itertools

def find_shortest_path(dict):
    items = ['B','C','D']
    min_path = float('inf')  # 无穷大
    path_A = None
    for path in itertools.permutations(items):
        current_path = dict['A'][path[0]] # 从A -> first
        for i in range(len(path) - 1):
            current_path += dict[path[i]][path[i+1]]
        current_path += dict[path[-1]]['A'] # last -> A
        if current_path < min_path:
            min_path = current_path
            path_A = ('A',) + path + ('A',)  # 元组拼接 () + () + ()
    return path_A,min_path



if __name__ == '__main__':
    dict = {
        'A':{'B':20,'C':42,'D':35},
        'B':{'A':20,'C':30,'D':34},
        'C':{'A':42,'B':30,'D':12},
        'D':{'A':35,'B':34,'C':12},
    }
    print((find_shortest_path(dict)))