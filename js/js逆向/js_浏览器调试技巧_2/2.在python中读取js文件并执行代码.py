import execjs

with open('test_run_func.js', 'r', encoding='utf-8') as f:
    js_code = f.read()

ctx = execjs.compile(js_code)

result = ctx.call('run_add_number', 10, 20)
print(result)

result = ctx.call('return_str', '你好')
print(result)
