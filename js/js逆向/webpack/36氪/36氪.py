import requests
import json
import os
import execjs
import time
headers = {
    "Accept": "*/*",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Content-Type": "application/json",
    "Origin": "https://36kr.com",
    "Pragma": "no-cache",
    "Referer": "https://36kr.com/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
cookies = {
    "Hm_lvt_713123c60a0e86982326bae1a51083e1": "1778073618",
    "HMACCOUNT": "AD328077018E6D24",
    "Hm_lvt_1684191ccae0314c6254306a8333d090": "1778073618",
    "sajssdk_2015_cross_new_user": "1",
    "sensorsdata2015jssdkcross": "%7B%22distinct_id%22%3A%2219dfd7245b51060-070405564dd6178-26061e51-1821369-19dfd7245b61b6f%22%2C%22%24device_id%22%3A%2219dfd7245b51060-070405564dd6178-26061e51-1821369-19dfd7245b61b6f%22%2C%22props%22%3A%7B%7D%7D",
    "Hm_lpvt_1684191ccae0314c6254306a8333d090": "1778074080",
    "Hm_lpvt_713123c60a0e86982326bae1a51083e1": "1778074080"
}
url = "https://gateway.36kr.com/api/mus/login/byMobilePassword"
dir_path = os.path.dirname(os.path.abspath(__file__))
with open(dir_path + "\\36氪.js", "r", encoding="utf-8") as f:
    js_code = f.read()
ctx = execjs.compile(js_code)

timestamp = int(time.time() * 1000)
data = {
    "krtoken": "",
    "partner_id": "web",
    "timestamp": timestamp,
    "param": {
        "countryCode": "86",
        "mobileNo": "FZIR+0ICSmCLK9Wf+Z48qJZLQYhPQtnA8YrybYmnCOrbwXG3FrBejJGQ4W9P5AqRm7Zk3BaYq/sIx3zLKYVm3kslNv7em2/YOsJqOPO0c8aC9oWHaK2zo3Vd1mIsy7f1EsU+wj3ImKz6T0satJvXot9G5/QBKevtzbhCBiWsmrE=",
        "password": "RAnBbH9yIfrtOBzQWQYt7ZlSIRf8rpoAt8CJViW9F+SsEnn9RYmOtDDIydam+/weIbXOMAQRXXpCKNtq/Js2JtgneE+eE/6dO+9X2AgSLAksdM0GwMDqU9TiJb/Bkd98SOl+BZkkKQuxMlTojhB9E7fvyVEBIhu3dpW0oBSc/wg="
    }
}
data['mobileNo'] = ctx.call("get_num", "13700000001")
data['password'] = ctx.call("get_num", "123456")
data = json.dumps(data, separators=(',', ':'))
response = requests.post(url, headers=headers, cookies=cookies, data=data)

print(response.text)
# print(response)