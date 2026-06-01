import asyncio

async def my_func_1():
    print('这是异步函数1')
    await asyncio.sleep(1)
    print('协程函数1执行完毕...')
async def my_func_2():
    print('这是异步函数2')
    await asyncio.sleep(2)
    print('协程函数2执行完毕...')

# 异步函数的调用
async def main():
    # 创建一个异步函数数组
    test_list = [asyncio.create_task(my_func_1()), asyncio.create_task(my_func_2())]
    # 执行异步函数
    await asyncio.wait(test_list)

asyncio.run(main())
