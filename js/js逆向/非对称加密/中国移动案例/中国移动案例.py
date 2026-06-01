import requests
import execjs
import os

headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": "https://login.10086.cn",
    "Pragma": "no-cache",
    "Referer": "https://login.10086.cn/html/login/email_login.html",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Mobile Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?1",
    "sec-ch-ua-platform": "\"Android\""
}
cookies = {
    "sendflag": "20260425221812211002"
}
url = "https://login.10086.cn/login.htm"

path = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(path, "中国移动案例.js"), 'r', encoding='utf-8') as f:
    js_code = f.read()
ctx = execjs.compile(js_code)

data = {
    "accountType": "02",
    "pwdType": "03",
    # "account": "qLt09ot+iBl1dXmtR++KUm+Q3FoX0DpzwEZIyjbTRskIs47xw/gjvRXFpZIk/SCwULuo/4iIg7TYHFEWaxEBhS52SAA7I2Uipqw7qkgFI1vZRQoIEXtaZ/nJ9yZQV0d9W8j6I6RibEytILEEibCvbArpNXHKI4Mp4n5g69UmwEpyG54Vyt9IGmDEUIh1JErArAu/Wvawzkt8ZlqGQB9G3+FOJSWikdLP4iXEMGi4jjRYM6MWX4rpMy9aM2Ck5GZ1d8+8gWKwm7UQaNw2Q4Zt9jskJw/EGWCVhcHPak04xwWYWyAYl6ty/z+odCUmkgHSoBX1b0mj74Cw8Qlvki5rQQ==",
    # "password": "YkXihgddskOSTqXlFQGKKGjCPMZUpKK5XdFJVYsraWIIvlNaNePfLcw5FZ2a+Fy2X6fyt5RpRGe5P0sbBPgz5mC9prloEHQJ/gmXZrr/mcHyKuwPgh1phlZGsj+mabYrVahSNLDT1MavfC2BDpHKt/bfcpgkTNEY8tkKlV2pDlBeQ32C4buyurgbPb/mU/mf81cDnnL2M8QDOJN0I5mJk20tLDcEkhmhL7B8uXUQyyCxthrzLOpP1QLU56LAC5DzXvbkgSpmdPLqBiAzxztO7wEfVB6JyNOaVQLAzSCvNVmoJJapCrV2SMANz4yOoXVfqwYVpxGpbFJkmxQN6OmeuA==",
    "account": str(ctx.call('et','admin@admin.com')),
    "password": str(ctx.call('et','admin')),
    "backUrl": "https://touch.10086.cn/i/",
    "rememberMe": "1",
    "channelID": "12014",
    "protocol": "https:",
    "loginMode": "03",
    "timestamp": "1777126840156"
}
response = requests.post(url, headers=headers, cookies=cookies, data=data)

print(response.text)
# print(response)