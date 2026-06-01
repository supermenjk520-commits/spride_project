import execjs
import subprocess

# with open('return_promise_data.js', 'r', encoding='utf-8') as f:
#     js_code = f.read()
#
# ctx = execjs.compile(js_code)

# result = ctx.call('promise_task')
# print(result)

# result = ctx.eval('promise_task().then(res => console.log(res));')
# print(result)


# 如果js文件中的代码是异步函数则使用subprocess执行
result = subprocess.run(['node', 'return_promise_data.js'], capture_output=True, text=True, encoding='utf-8')
print(result.stdout)


"""
如果后期进行逆向的过程中遇到异步加解密, 则直接使用subprocess执行脚本或者将这个异步函数移到express中返回到接口, 通过python请求接口获取
"""