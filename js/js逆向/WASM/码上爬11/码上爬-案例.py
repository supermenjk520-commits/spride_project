import time
import requests
import pywasm

headers = {
    "accept": "*/*",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.mashangpa.com/problem-detail/11/",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36"
}
cookies = {
    "Hm_lvt_0d2227abf9548feda3b9cb6fddee26c0": "1778426161",
    "HMACCOUNT": "AD328077018E6D24",
    "sessionid": "hhwup9udod10b7dg6w3lqveijfwhbqgf",
    "Hm_lpvt_0d2227abf9548feda3b9cb6fddee26c0": "1778426231"
}
url = "https://www.mashangpa.com/api/problem-detail/11/data/"

ans = 0
for page in range(1,21):
    _ts = int(time.time())
    vm = pywasm.load('./encrypt.wasm')
    m = vm.exec('encrypt', [page, _ts])
    params = {
        "page": page,
        "m": m,
        "_ts": _ts
    }
    response = requests.get(url, headers=headers, cookies=cookies, params=params)
    ans += sum(response.json()['current_array'])
    print(response.json()['current_array'])
    print(ans)