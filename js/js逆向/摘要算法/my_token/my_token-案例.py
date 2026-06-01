import requests
import execjs
import time
headers = {
    "accept": "*/*",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "origin": "https://www.mytokencap.com",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.mytokencap.com/",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "cross-site",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36"
}
url = "https://api.mytoken.info/ticker/currencyranklist"

with open('my_token-案例.js', 'r', encoding='utf-8') as f:
    code = f.read()
cxt = execjs.compile(code)
result = cxt.call('get_prams')
# print(timestamp)
for page in range(1,6):
    params = {
        "pages": f"{page},1",
        "sizes": "100,100",
        "subject": "market_cap",
        "language": "en_US",
        "legal_currency": "USD",
        # "code": "07ea5c4266fe7677b43770334d183e07",
        "code": result["code"],
        "timestamp": result["time"],
        "platform": "web_pc",
        "v": "0.1.0",
        "mytoken": ""
    }
    response = requests.get(url, headers=headers, params=params)

    # print(response.text)
    print(response.text)