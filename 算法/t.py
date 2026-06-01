

n = int(input())

str_list = ['Z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
ans = ''

while n:
  ans = str_list[n%26] + ans
  if n % 26:
    n //= 26
  else:
    n = n // 26 - 1

print(ans)
