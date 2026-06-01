

# 求解  aX + bY = m  中的x ,y
'''
  ax + by = gcb(a,b)
  ax + b(x%y) = gcb(a,a%b)
  ax1 + by1 = bx2 + (a - (a // b) * b ) * y2
  ax1 + by1 = ay2 + b(x2 -(a // b) * y2)
  x1 = y2
  y1 = (x2 -(a // b) * y2)
'''
def expgcd(a,b):
    # 求解ax + by = gcd(a,b) 的任意一组解
    if b == 0:
        return a,1,0
    g,x2,y2 = expgcd(a,a%b)
    x1,y1 = y2,x2 - (a // b) * y2
    return g,x1,y1

print(expgcd(2,2))