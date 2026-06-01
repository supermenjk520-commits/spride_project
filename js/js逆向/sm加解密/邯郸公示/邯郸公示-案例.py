import requests
import os
import execjs

headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "C-GATEWAY-QUERY-ENCRYPT": "1",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Pragma": "no-cache",
    "Referer": "https://credit.hd.gov.cn/xyxxgs/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "x-gateway-body": "blob"
}
cookies = {
    "_gscu_2016493642": "78331964juv5fx10",
    "_gscbrs_2016493642": "1",
    "_gscs_2016493642": "t78334325lpswkg10|pv:1"
}
url = "https://credit.hd.gov.cn/zx_website/website/sgs/xzxkfr"
dir_path = os.path.dirname(os.path.abspath(__file__))

ctx_encrypt = execjs.compile(dir_path + "./邯郸公示-prams.js", "r", encoding="utf-8").read()

ctx_decrypt = execjs.compile(open(dir_path + "./邯郸公示-response.js", "r", encoding="utf-8").read())
for page in range(1,2):
    params_dict = ctx_encrypt.call("encrypt_params",page)
    # print(params_dict)
    params = {
        "version": "1.0",
        "appId": "27IGtFrNFDc",
        "signType": "SM2",
        "encryptType": "SM4",
        "nonceStr": params_dict["nonceStr"],
        "timestamp": str(params_dict["timestamp"]),
        "queryContent": params_dict["queryContent"],
        "sign": params_dict["sign"]
    }
    response = requests.get(url, headers=headers, cookies=cookies, params=params)
    data = ctx_decrypt.call("decrypt_response",list(response.content))

    print(data)
    # print(list(response.content))
    # print(response)