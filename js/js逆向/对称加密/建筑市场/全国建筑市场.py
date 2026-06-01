import requests
import execjs

headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Pragma": "no-cache",
    "Referer": "https://jzsc.mohurd.gov.cn/data/company",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "accessToken;": "",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "timeout": "30000",
    "v": "231012"
}
cookies = {
    "Hm_lvt_b1b4b9ea61b6f1627192160766a9c55c": "1777038502",
    "Hm_lpvt_b1b4b9ea61b6f1627192160766a9c55c": "1777038502",
    "HMACCOUNT": "AD328077018E6D24"
}
url = "https://jzsc.mohurd.gov.cn/APi/webApi/dataservice/query/comp/list"

with open('全国建筑市场案例.js', 'r', encoding='utf') as f:
    js_code = f.read()
    ctx = execjs.compile(js_code)
for page in range(1,31):
    params = {
        "pg": str(page),
        "pgsz": "15",
        "total": "450"
    }
    response = requests.get(url, headers=headers, cookies=cookies, params=params).text
    decrypt_data = ctx.call('b',response)
    print(decrypt_data)
    # print(response.text)
    # print(response)