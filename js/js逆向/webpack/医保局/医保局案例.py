import requests
import json
import os
import execjs



headers = {
    "Accept": "application/json",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Content-Type": "application/json",
    "Origin": "https://fuwu.nhsa.gov.cn",
    "Pragma": "no-cache",
    "Referer": "https://fuwu.nhsa.gov.cn/nationalHallSt/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "X-Tingyun": "c=B|4Nl_NnGbjwY;x=cddca156603848a4",
    "channel": "web",
    "contentType": "application/x-www-form-urlencoded",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "x-tif-nonce": "T0ftWtYN",
    "x-tif-paasid": "undefined",
    "x-tif-signature": "c135eb9baa09f4730715b865c474280cdee900c902b79481d3fa2f150c359349",
    "x-tif-timestamp": "1778080740"
}
cookies = {
    "acw_tc": "3ccdc17217780807270992351ef9b1d9de05b9a477b4da794dca9cfdbc321b",
    "yb_header_active": "-1",
    "amap_local": "450300"
}
url = "https://fuwu.nhsa.gov.cn/ebus/fuwu/api/nthl/api/CommQuery/queryFixedHospital"
dir_path = os.path.dirname(os.path.realpath(__file__))
with open(os.path.join(dir_path, '医保局案例.js'), 'r', encoding='utf-8') as f:
    js_code = f.read()
cxt = execjs.compile(js_code)
for page in range(1,10):

    request_header = cxt.call('encrypt_request', page)

    # 确保header的值都是字符串类型
    headers["x-tif-nonce"] = str(request_header['headers']["x-tif-nonce"])
    headers["x-tif-timestamp"] = str(request_header['headers']["x-tif-timestamp"])
    headers["x-tif-signature"] = str(request_header['headers']["x-tif-signature"])

    data = {
        "data": {
            "data": {
                "encData": "3DFBCA4667B978F639BB23B95DCE4CC74CE34C33DC32F1068E9E23CA546C9EA8CCD20943B4DAE96380B41164D761DE9742C84A985FE3BABC31CB352556BB87C9C1495DB24A29AB6BC3A85AB7FCA00F33C56677481A67C67F739EE2C7D589054DC373615B5DDB33C24C5B31E61CB7643E00DDA865C3B75C85735F0744B0227B5CD0B4E7BB97C60BF8E5275CAFCAFD1E13E384C10195003FD638576645B5EF45EA"
            },
            "appCode": "T98HPCGN5ZVVQBS8LZQNOAEXVI9GYHKQ",
            "version": "1.0.0",
            "encType": "SM4",
            "signType": "SM2",
            "timestamp": 1778080740,
            "signData": "TjqN5+pz7JU6/qinVK4V01ZMnnDzykraONrRnEskplMac9rQ8MPk90urEEKj0g2ZjrG/NbsNo37EaR8SUAJr+w=="
        }
    }
    data = json.dumps(data, separators=(',', ':'))

    response = requests.post(url, headers=headers, cookies=cookies, data=data)
    result = cxt.call('decrypt_data', response.json())
    print(result)
    # print(response.text)
    # print(response)