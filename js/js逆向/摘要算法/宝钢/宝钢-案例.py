import requests
import json
import execjs


url = "https://cmsauth.baowugroup.com/v1/web/api/content/list"
params = {
    "domainId": "12"
}

ctx = open('宝钢案例.js','r',encoding='utf-8').read()
for page in range(1,6):
    result = execjs.compile(ctx).call('get_headers',page)
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "zh-CN,zh;q=0.9",
        "Cache-Control": "no-cache",
        "Connection": "keep-alive",
        # "Content-Md5": "2fab58aaa35544d9c44bd789aa6af1cb",
        "Content-Md5": result["Content-Md5"],
        "Content-Type": "application/json;charset=UTF-8",
        "Origin": "https://www.baosteel.com",
        "Pragma": "no-cache",
        "Referer": "https://www.baosteel.com/",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "cross-site",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
        "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        # "x-date": "1776863038",
        # "x-nonce": "5276317024",
        # "x-signature": "179916AFE375D0E3B5F53FDF8EAF6E6E804FFA8A",
        # "x-user": "0/56f5cff3cad14853a44782c2c689ab2a",
        "x-date": str(result["x-date"]),
        "x-nonce": result["x-nonce"],
        "x-signature": result["x-signature"],
        "x-user": result["x-user"]
    }
    data = {
        "pageNo": page,
        "pageSize": 12,
        "condition": {
            "nodeId": 436
        }
    }
    data = json.dumps(data, separators=(',', ':'))
    response = requests.post(url, headers=headers, params=params, data=data)

    # print(response.text)
    print(response.json())