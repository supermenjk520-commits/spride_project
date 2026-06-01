import requests
import execjs

headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Origin": "https://www.qimai.cn",
    "Pragma": "no-cache",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
cookies = {
    "PHPSESSID": "vmui8b54bkc507amlgrtasb0f5",
    "qm_check": "A1sdRUIQChtxen8pI0dAMRcOUFseEHBeQF0JTjVBWCwycRd1QlhAXFEGFUdASAFKBQcCBA8IDBFFIg4aHRoOBnMDARlGR2dQOVdICAolAGgCHBl0B3xUV05KVFsZXVJRWxsKFghJVktYVElWBRVP",
    "gr_user_id": "9ce83e39-2966-4f47-901b-0037b44175cf",
    "aso_ucenter": "3b610NnY5UPfBDotJZ%2BGDVVKIYx2syaT%2FickoFm4UAGkFti3MXBJui5zDnH%2Bw8n5j88",
    "USERINFO": "cvpI64mvPAXU1apWNCo3c2Xt49WwwzSXDrqq5D4fC16VCZnQwDYa%2FFtqgXNETC3%2BKpxgu7RyT0CkKJI%2BaBmJ7hJqjCHko3dzxfb1Q0IKVWFOefGFDK2B4X2zxnozArqWm41VpPTEl7ENVN4xZ1QZIw%3D%3D",
    "ada35577182650f1_gr_last_sent_cs1": "qm27658328394",
    "AUTHKEY": "HUNAE9UXiFJY6CGpEFxtjYxO4Dsinrla8oM0ylQI7EJ5YNfzM2BjpFjShKaICYGW1RbpfyFPYtzUpMvpofCToh7Q3SBLA515G5OjmC%2BzDGVFqV9ejKi7Cw%3D%3D",
    "ada35577182650f1_gr_session_id": "257b0109-cd8e-499b-95b0-1d7a78e94096",
    "ada35577182650f1_gr_last_sent_sid_with_cs1": "257b0109-cd8e-499b-95b0-1d7a78e94096",
    "ada35577182650f1_gr_session_id_sent_vst": "257b0109-cd8e-499b-95b0-1d7a78e94096",
    "ada35577182650f1_gr_cs1": "qm27658328394",
    "synct": "1776664864.842",
    "syncd": "-4479"
}
url = "https://api.qimai.cn/rank/offline"
with open('./1.七麦数据.js', 'r', encoding='utf-8') as f:
    js_code = f.read()
cxt = execjs.compile(js_code)

params = {
    # "analysis": "eCRbWihbVghUX1xMCwdfWgwIAihbSEsABQNTU1kMAVdXJ0tL",
    "analysis": cxt.call("get_analysis",1),
    "option": "4",
    "sdate": "",
    "edate": ""
}
response = requests.get(url, headers=headers, cookies=cookies, params=params)

# print(response.text)
print(response.json())