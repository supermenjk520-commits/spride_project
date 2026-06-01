import requests
import os
import execjs

headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Auth-Plus;": "",
    "Cache-Control": "no-cache",
    "Client-Encrypt": "v1.1",
    "Connection": "keep-alive",
    "Origin": "https://www.hanghangcha.com",
    "Pragma": "no-cache",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "clientInfo": "web",
    "clientVersion": "1.0.7",
    "currentHref": "https://www.hanghangcha.com/hhcreport",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
cookies = {
    "Hm_lvt_1521e0fb49013136e79181f2888214a7": "1778309036",
    "Hm_lpvt_1521e0fb49013136e79181f2888214a7": "1778309036",
    "HMACCOUNT": "AD328077018E6D24",
    "JSESSIONID": "8AE1D91E2C038E41885FCF444EA5B765",
    "_ACCOUNT_": "YTFkOTAwMmNlNzZhNGYwY2JmYjRkNzM3YmE2MzU3N2ElNDAlNDBtb2JpbGU6MTc3OTUyMDAwMzAyNTo2NDAzODRlZWMzOWJhYmMyN2YxZjE5OTU1MzY0NTgyNQ"
}
url = "https://api.hanghangcha.com/hhc/member/industry/getReportList"
dir_path = os.path.dirname(os.path.realpath(__file__))
with open(dir_path + "./行行查案例.js", "r", encoding="utf-8") as f:
    js_code = f.read()
ctx = execjs.compile(js_code)

for page in range(0,6):
    params = {
        "filter": "{\"reportType\":null,\"limit\":10,\"skip\":%d}"%(page*10)
    }
    response = requests.get(url, headers=headers, cookies=cookies, params=params)
    encrypt_data = response.json()['data']
    result = ctx.call('get_data',encrypt_data)
    print(result)
    # print(response)