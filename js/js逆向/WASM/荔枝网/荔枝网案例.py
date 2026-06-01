import requests


headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "content-type": "application/json",
    "origin": "https://www.gdtv.cn",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.gdtv.cn/",
    "sec-ch-ua": "\"Chromium\";v=\"148\", \"Google Chrome\";v=\"148\", \"Not/A)Brand\";v=\"99\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-site",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36",
    "x-itouchtv-ca-key": "89541943007407288657755311868534",
    "x-itouchtv-ca-signature": "OEjYgCQJ0B6KbePiRKte/zyMQO4X5sWqELuAy2HOAO0=",
    "x-itouchtv-ca-timestamp": "1779116439944",
    "x-itouchtv-client": "WEB_PC",
    "x-itouchtv-device-id": "WEB_6828e9b0-52c6-11f1-b349-4d07a921a959"
}
url = "https://gdtv-api.gdtv.cn/api/channel/v1/news"
params = {
    "beginScore": "0",
    "channelId": "42",
    "pageSize": "11"
}
response = requests.get(url, headers=headers, params=params)

print(response.text)
print(response)