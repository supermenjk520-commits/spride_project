
T = int(input())
fn = [0,1]

for _ in range(T):
  n = int(input())
  [fn.append(fn[-1] + fn[-2]) for _ in range(n)]
  num = fn[n] % 1000000007
  print(num)