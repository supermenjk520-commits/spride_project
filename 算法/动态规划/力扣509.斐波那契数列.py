class Solution:
    def fib(self, n: int) -> int:
        #  初始化数组
        pd = [0,1]
        # 确定递推公式
        # pd[n] = pd[n - 1] + pd[n - 2]
        if n > 1:
            for i in range(2,n + 1):
                pd.append(pd[i - 1] + pd[i - 2])
        else:
            pd[n] = 1
        return pd[n]

if __name__ == '__main__':
    s = Solution()
    print(s.fib(2))
    print(s.fib(3))
    print(s.fib(4))