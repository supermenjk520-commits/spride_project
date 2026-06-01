import requests
import execjs
import os

headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": "https://www.birdreport.cn",
    "Pragma": "no-cache",
    "Referer": "https://www.birdreport.cn/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "requestId": "7600fd577e64f740887866972488cb42",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sign": "43a4c4a5dfd5f2dbce596db150fbe880",
    "timestamp": "1777386711000"
}

url = "https://api.birdreport.cn/front/activity/search"
path = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(path,'中国观鸟记录.js'),'r',encoding='utf-8') as f:
    js_code = f.read()
ctx = execjs.compile(js_code)

for page in range(1,2):
    result = ctx.call('get_info',page)
    headers['requestId'] = result['requestID']
    headers['timestamp'] = str(result['timestamp'])
    headers['sign'] = result['sign']
    encrypt_data = result['prom']
    # data = {
    #     "oKkrX3g65v1lC70NUkFmKBfpa4ESsizmGXnYKRG0PqfIsyVli3BppE41SDRWFc5KGeMJzO8V3wF5lgsfA0USqmaIj/mMmskYvWyhk4MNJekykyOrpDleMWE58zy2pdITiN7mtkFZXVsDRbxukv6nPLmm2CZ7mPYC7zAf/5yL0JA": ""
    # }
    response = requests.post(url, headers=headers, data=encrypt_data)
    # print(response.text)

    decrypt_data = ctx.call('aes_decrypt',response.json()['data'])
    print(decrypt_data)
    # print(response.text)
    # print(response)