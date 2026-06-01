import requests
import json
import execjs
import os

# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))

headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Content-Type": "application/json;charset=UTF-8",
    "Origin": "https://www.swguancha.com",
    "Pragma": "no-cache",
    "Referer": "https://www.swguancha.com/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "deviceType": "1",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
url = "https://app.swguancha.com/client/v1/article/client/page"

with open(os.path.join(script_dir, '数位观察案例.js'), 'r', encoding='utf') as f:
    js_code = f.read()
    ctx = execjs.compile(js_code)

for page in range(1,5):
    data = {
        "queryType": 3,
        "current": page,
        "size": 20
    }
    data = json.dumps(data, separators=(',', ':'))
    response = requests.post(url, headers=headers, data=data).text
    encrypt_data = ctx.call('get_data', response)
    print(encrypt_data)
    # print(response.text)
    # print(response)