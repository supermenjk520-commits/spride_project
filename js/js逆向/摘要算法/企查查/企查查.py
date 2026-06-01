import requests
import json
import execjs
import re
ctx = execjs.compile(open('t.js', 'r', encoding='utf-8').read())

def get_data():
    page = 2
    headers_info = ctx.call("get_hader",page)
    headers = {
        # "3501dec9e3ec7404295c": "96ac89314f9407e97728f19852205e22b26a9a232d06819f9c5d008bc7af2b547db80d0fcd42b6a1edf40a6a36e54ce4c8bd8ae509f8610c2211d6d53b785ce9",
        headers_info["key"]: headers_info["val"],
        "accept": "application/json, text/plain, */*",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "content-type": "application/json",
        "origin": "https://www.qcc.com",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://www.qcc.com/web/search?key=%E5%B0%8F%E7%B1%B3&p=2",
        "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
        "x-pid": "04919b5ddedf640fc008ceb7bf8d33cb",
        "x-requested-with": "XMLHttpRequest",
        # 'cookie':'QCCSESSID=36a17466784fb0b15c15bccc4c; qcc_did=9b159b2a-7ee6-4f68-ba2e-3fcdddc551ad; _c_WBKFRo=lzuhLInXvHe8b2y0D91JM28zxtyayOLIlwbu1hA2; acw_tc=781bad3c17770362603588407e32b58e37a5e644259db55b32646a00'
        # 'cookie': 'qcc_did=7b4e510b-ff60-4e45-a3f4-57f8e7445736; QCCSESSID=7c8431a5e10eab7ac3cd41cc15; UM_distinctid=19db03900a6408-0792ef6425d2298-26061e51-1fa400-19db03900a71967; _c_WBKFRo=XobzFJfAiKpTbxgXgyR4TYLH1EoUSPDOntQE2Nnb; acw_tc=781bad1317769540250194114e2499d4fcb4752e86018b6eb99485c627b24a; CNZZDATA1254842228=1782501486-1776778019-https%253A%252F%252Fwww.google.com%252F%7C1776954035',

    }
    # cookies = {
    #     "QCCSESSID": "36a17466784fb0b15c15bccc4c",
    #     "qcc_did": "9b159b2a-7ee6-4f68-ba2e-3fcdddc551ad",
    #     "_c_WBKFRo": "lzuhLInXvHe8b2y0D91JM28zxtyayOLIlwbu1hA2",
    #     "acw_tc": "781bad1217769554122493060e40b484cdced1a4da507ff7036cebff1e54a9"
    # }
    url = "https://www.qcc.com/api/search/searchmulti"
    data = {
        "searchKey": "小米",
        "pageIndex": page,
        "pageSize": 20
    }
    data = json.dumps(data, separators=(',', ':'))
    response = requests.post(url, headers=headers, data=data)

    print(response.text)
    # print(response.json())

if __name__ == '__main__':
    get_data()