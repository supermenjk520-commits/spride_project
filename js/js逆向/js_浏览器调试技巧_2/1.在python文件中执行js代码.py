# pip install pyexecjs2
import execjs

js_code = """
function run_task(number_1, number_2) {
    return number_1 + number_2;
}
"""

# 1.检测js执行环境
# print(execjs.get())

# 2.编译js代码
ctx = execjs.compile(js_code)

# 3.执行js代码
# result = ctx.call('run_task', 5, 3)
# print(result)

result = ctx.eval('run_task(10, 20)')
print(result)
