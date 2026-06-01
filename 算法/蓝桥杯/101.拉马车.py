

from collections import deque

a = deque(input())
b = deque(input())

desk = []
step = 0
turn = 'A'
while True:
    step += 1
    if step == 1000:
        print(-1)
        break
    # 如果玩家A没牌则玩家B赢
    if not a:
        print(''.join(b))
        break
    if not b:
        print(''.join(a))
        break
    # 当前玩家出牌
    if turn == 'A':
        card = a.popleft()
    else:
        card = b.popleft()
    desk.append(card)

    # 如果存在赢牌，获取对应的索引
    if card in desk[:-1]:
        idx = desk.index(card)
        win = desk[idx:]
        if turn == 'A':
            a.extend(reversed(win))
        else:
            b.extend(reversed(win))
        desk = desk[:idx]
    else:
        turn = 'B' if turn == 'A' else 'A'
