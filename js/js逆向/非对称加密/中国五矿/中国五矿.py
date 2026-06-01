import requests
import json
import execjs
import os
headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Content-Type": "application/json",
    "Origin": "https://ec.minmetals.com.cn",
    "Pragma": "no-cache",
    "Referer": "https://ec.minmetals.com.cn/open/home/platform-info",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
cookies = {
    "__jsluid_s": "90b9524120af656dc6349127011a6ce3",
    "SUNWAY-ESCM-COOKIE": "97653c2d-33b3-4bd4-9e2d-6f256b540f40",
    "JSESSIONID": "1F6CA45D7AD5745FBCBFBC14F4F55339"
}
url = "https://ec.minmetals.com.cn/open/homepage/tzggs/by-bz-page"

dir_path = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(dir_path, "./中国五矿.js"), 'r', encoding='utf-8') as f:
    js_code = f.read()

ctx = execjs.compile(js_code)

for page in range(1,5):
    public_key = requests.post(url="https://ec.minmetals.com.cn/open/homepage/public", headers=headers, cookies=cookies).text
    # data = {
    #     "param": "GxkrUWMBJw9g2oZ4IlYfLyC8XDMaVwlVFryDZfVLJxYH0iyB+y07bGTMGoj3+1ItM3L/4aEGOE8nqPns00aPWpAUt8iDHuVrPDUuHFXXbIzRW2Bm/9oMUM8yfmYXbnH6uSxFp7p1VU96q6XrfOtewFAeb6XdVlTzUmNduoOK3l0="
    # }
    data = {
        "param": ctx.call('get_data',public_key,page)
    }
    data = json.dumps(data, separators=(',', ':'))
    response = requests.post(url, headers=headers, cookies=cookies, data=data)

    print(response.json())
    # print(response)