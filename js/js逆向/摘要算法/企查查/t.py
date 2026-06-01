import requests
import json
import execjs


js = execjs.compile(open('t.js', encoding='utf-8').read())
page = 2
hea = js.call('get_hader', page)
headers = {
    # "3501dec9e3ec7404295c": "ea2520be9d32b220fc270f745cc3dc2a0b98c5256bf74a41bd124e4aa5626c082f502c736601ff0cdbe1ae93c96a31b2b1e2d439308eaa98c26789eb108de03d",
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "content-type": "application/json",
    "origin": "https://www.qcc.com",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.qcc.com/web/search?key=%E5%B0%8F%E7%B1%B3&p=2",
    "sec-ch-ua": "\"Not(A:Brand\";v=\"99\", \"Google Chrome\";v=\"133\", \"Chromium\";v=\"133\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36",
    "x-pid": "0b2151a6b92a7238c1c25d19334dda86",
    'cookie': 'qcc_did=7b4e510b-ff60-4e45-a3f4-57f8e7445736; QCCSESSID=7c8431a5e10eab7ac3cd41cc15; UM_distinctid=19db03900a6408-0792ef6425d2298-26061e51-1fa400-19db03900a71967; _c_WBKFRo=XobzFJfAiKpTbxgXgyR4TYLH1EoUSPDOntQE2Nnb; acw_tc=781bad1317769540250194114e2499d4fcb4752e86018b6eb99485c627b24a; CNZZDATA1254842228=1782501486-1776778019-https%253A%252F%252Fwww.google.com%252F%7C1776954035',
    "x-requested-with": "XMLHttpRequest"
}

# cookies = {
#     "QCCSESSID": "36a17466784fb0b15c15bccc4c",
#     "qcc_did": "9b159b2a-7ee6-4f68-ba2e-3fcdddc551ad",
#     "_c_WBKFRo": "lzuhLInXvHe8b2y0D91JM28zxtyayOLIlwbu1hA2",
#     "acw_tc": "781bad1217769554122493060e40b484cdced1a4da507ff7036cebff1e54a9"
# }
headers[hea['key']] = hea['val']
url = "https://www.qcc.com/api/search/searchMulti"
data = {
    "searchKey": "小米",
    "pageIndex": page,
    "pageSize": 20
}
data = json.dumps(data, separators=(',', ':'))
response = requests.post(url, headers=headers,data=data)

print(response.text)
print(response)